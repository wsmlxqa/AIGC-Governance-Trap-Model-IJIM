"""Independent payoff-cell audit and cross-solver check. Run after run_revision."""
from pathlib import Path
from itertools import product
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import expit, logit
root=Path(__file__).resolve().parent.parent/'Data'
def load(name):
    return np.loadtxt(root/(name+'.csv'),delimiter=',',skiprows=1)
def cells(a,b,g,p):
    f,u,E,c,k,w,h,F=p
    loss=(1-h)*(1-a*u)
    platform=-50-a*c-(1-a)*f-(1-b)*(40+(1-a)*30*g)
    creator=80 if b else loss*E-60-(50+25 if g else a*u*50)-a*u*F
    user=1 if b else -loss+w*(g+(1-g)*a*u)
    return np.array([platform,creator,user-k*g])
def differences(x,p):
    d=np.zeros(3)
    for y in product([0,1],repeat=3):
        weights=np.where(y,x,1-x)
        d+=cells(*y,p)*(2*np.array(y)-1)*weights[[1,0,0]]*weights[[2,2,1]]
    return d
def gaps(x,p):
    a,b,g=x
    f,u,E,c,k,w,h,F=p
    A=(1-h)*E
    return np.array([f-c+30*g*(1-b),140-A+a*u*(A+50+F)+g*(75-a*u*50),w*(1-b)*(1-a*u)-k])
def eig(p):
    f,u,E,c,k,w,h,F=p
    A=(1-h)*E
    L=f-c
    D=140-A
    B=D+u*(A+50+F)
    G=B+75-50*u
    Z=w*(1-u)-k
    return np.array([[L,D,w-k],[L+30,D+75,k-w],[L,-D,-k],[L,-D-75,k],
                     [-L,B,Z],[-L-30,G,-Z],[-L,-B,-k],[-L,-G,k]])
rng=np.random.default_rng(42)
for row in load('scenarios')[::4]:
    p=row[2:10]
    for n,y in enumerate(product([0,1],repeat=3)):
        np.testing.assert_allclose(eig(p)[n],(1-2*np.array(y))*differences(np.array(y),p),atol=1e-10)
    for x in rng.random((10,3)):
        np.testing.assert_allclose(differences(x,p),gaps(x,p),atol=1e-10)
    # Solve independently from cell differences by bilinear interpolation.
    grid=np.array([differences(np.array(y),p) for y in product([0,1],repeat=3)]).reshape(2,2,2,3)
    def rhs(t,z):
        a,b,g=expit(z)
        return np.einsum('i,j,k,ijkm->m',[1-a,a],[1-b,b],[1-g,g],grid)
    sol=solve_ivp(rhs,(0,100),logit([.3,.5,.4]),method='DOP853',rtol=1e-10,atol=1e-12)
    assert sol.success
    err=max(abs(expit(sol.y[:,-1])-row[10:13]))
    print('Set %2d   max endpoint difference %.4g'%(row[0],err))
    assert err<1e-5
for i in range(1,5):
    m=load('grid%d'%i)[:,13].reshape(-1,4)
    print(i,'counts',np.unique(m,return_counts=True),'mixed cells',sum(np.ptp(m,axis=1)>0))
assert np.array_equal(load('long')[load('long')[:,1]==1,13],load('scenarios')[::4,13])
for row in load('HP_ranges')[::2]:
    other=load('HP_ranges')[int(2*row[0]-1)]
    assert np.max(abs(row[2:]-other[2:])) < 1e-4
assert list(load('scenarios')[::4,13]) == [3,0,7,7,7,3,2,0,2,7,6,3]
for i in range(1,5):
    for r in load('grid%d'%i):
        if r[13]:
            c=r[10:13].round()
            assert 1+np.dot([4,2,1],c)==r[13]
            assert max(eig(r[2:10])[int(r[13])-1]) < -1e-9
# Cross-check archived trajectory samples against the numerical decision rule.
rows=load('scenarios')
long=load('long')
tr=load('trajectories')
draw=load('paths')
ranges=load('HP_ranges')
X=np.array([[.3,.5,.4],[.1,.3,.2],[.5,.5,.5],[.7,.7,.6]])
assert rows.shape==(48,16) and long.shape==(15,16)
assert np.isfinite(tr).all() and ((tr[:,4:]>=0)&(tr[:,4:]<=1)).all()
for T,data in [(100,rows),(200,long)]:
    for r in data:
        i,j=map(int,r[:2])
        path=tr[(tr[:,0]==i)&(tr[:,1]==j)&(tr[:,2]==T),3:]
        assert np.all(np.diff(path[:,0])>0) and path[0,0]==0 and path[-1,0]==T
        np.testing.assert_allclose(path[0,1:],X[j-1],atol=1e-14)
        np.testing.assert_allclose(path[-1,1:],r[10:13],atol=1e-14)
        if T==100 and j==1:
            np.testing.assert_array_equal(draw[draw[:,0]==i,1:],path)
        times=np.linspace(.9*T,T,201)
        idx=np.searchsorted(path[:,0],times-1e-10)
        np.testing.assert_allclose(path[idx,0],times,atol=1e-10,rtol=0)
        v=path[-1,1:]; c=np.rint(v); n=int(c@[4,2,1])
        speed=max(abs(v*(1-v)*gaps(v,r[2:10])))
        tail=path[idx,1:]
        assigned=(np.max(abs(tail-c))<1e-6 and speed<1e-6 and max(eig(r[2:10])[n])< -1e-9)
        assert int(r[13])==(n+1 if assigned else 0)
        np.testing.assert_allclose(np.ptp(tail,axis=0).max(),r[14],atol=1e-12)
        if i==8:
            h=path[path[:,0]>=T-10,2:]
            check=ranges[(ranges[:,0]==j)&(ranges[:,1]==T)][0,2:]
            np.testing.assert_allclose(check,np.stack([h.min(0),h.max(0)],axis=1).ravel(),atol=1e-12)
for k,counts in enumerate([{0:11,3:88,7:66},{0:38,2:55,6:36,7:36},
                           {0:24,2:5,3:4,7:21},{0:2,1:4,2:12}],1):
    r=load('grid%d'%k)
    assert np.all(np.ptp(r[:,13].reshape(-1,4),axis=1)==0)
    for j in range(1,5):
        codes=r[r[:,1]==j,13]
        assert dict(zip(*np.unique(codes,return_counts=True)))==counts
    assert len(np.unique(r[:,1:10],axis=0))==len(r)
print('All checks passed.')
