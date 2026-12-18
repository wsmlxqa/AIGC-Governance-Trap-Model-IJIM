# coding: utf-8

# Academic Figure Skill Typography Baseline — COPY VERBATIM, place at TOP of script
import matplotlib as mpl
mpl.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Helvetica", "Liberation Sans"],
    "font.size": 8,
    "axes.titlesize": 8,
    "axes.labelsize": 8,
    "xtick.labelsize": 7,
    "ytick.labelsize": 7,
    "legend.fontsize": 8,
    "figure.titlesize": 9,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.linewidth": 0.6,
    "xtick.direction": "out",
    "ytick.direction": "out",
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "legend.frameon": False,
})


# Academic Figure Skill Nature/Cell/Science Color Palette -- COPY VERBATIM
CATEGORICAL = ["#2166AC", "#B2182B", "#1B7837", "#F1A340", "#762A83", "#666666"]
CATEGORICAL_EXTENDED = [
    "#2166AC", "#B2182B", "#1B7837", "#F1A340", "#762A83", "#666666",
    "#4393C3", "#D6604D", "#5AAE61", "#B35806", "#9970AB", "#999999",
]
DIVERGING   = ["#2166AC", "#F7F7F7", "#B2182B"]
SEQUENTIAL  = ["#F7FBFF", "#6BAED6", "#08306B"]
ACCENT_RED  = "#B2182B"
GREY        = "#999999"
BLACK       = "#222222"

import numpy as np
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from pathlib import Path
import fitz
from PIL import Image
mpl.rcParams.update({'pdf.fonttype':42,'svg.fonttype':'none','font.size':9,'axes.labelsize':9,'xtick.labelsize':8,'ytick.labelsize':8,'legend.fontsize':8.6,'axes.edgecolor':'#7c90a3','axes.labelcolor':'#19334b','text.color':'#19334b','xtick.color':'#34495c','ytick.color':'#34495c','xtick.major.size':2.5,'ytick.major.size':2.5,'path.simplify':False})
N='#18354d';R='#b03253';B='#2166ac';G='#008271';P='#6753a4';Y='#f3c264';L='#e5ecf1'
names=['scenario_trajectories','high_return_dynamics','governance_thresholds','parameter_sensitivity','additional_sensitivity','settlement_timing']
def data(n):return np.genfromtxt('Data/'+n+'.csv',delimiter=',',names=True)
D=data('paths');S=data('scenarios')
assert all(np.all((D[k]>=0)&(D[k]<=1)) for k in 'abg')
def start(h):
 global f,H
 H=h;f=plt.figure(figsize=(160/25.4,H/25.4))
def text(x,y,s,c=N,z=9,w='normal',align='left'):
 f.text(x/160,1-y/H,s,color=c,size=z,weight=w,ha=align,va='center')
def panel(i,x,y,w,h,t):
 text(x-11,y-(13 if H in (77,116) and i<2 else 6),chr(65+i),N,11,'bold');text(x-5,y-(13 if H in (77,116) and i<2 else 6),t,N,9.4,'bold')
 return f.add_axes([x/160,1-(y+h)/H,w/160,h/H])
def save(i):
 n=names[i-3];f.savefig('Figures/'+n+'.pdf');f.savefig('preview/'+n+'.png',dpi=300);f.savefig('preview/'+n+'.svg');plt.close(f)
def line(a,x,y,c,lab,ls='-'):
 a.plot(x,y,c=c,label=lab,lw=1.65,ls=ls)
def zero(a):
 a.axhline(0,c='#74899b',lw=.7);a.margins(x=0)
def leg(a):a.legend(loc='lower left',bbox_to_anchor=(-.04,1.01),borderaxespad=0,ncol=2,columnspacing=1,handlelength=1.7,handletextpad=.5)
def mark(a,v,c):
 a.axvline(v,c=c,lw=.85,ls=(0,(2,2)));a.scatter(v,0,s=30,fc=c,ec='white',zorder=6)
colors={0:L,1:B,2:R,3:Y,6:P,7:G}
def heat(a,j,x,y):
 d=data('grid%d'%j);xs=np.unique(d[x]);ys=np.unique(d[y]);dx,dy=xs[1]-xs[0],ys[1]-ys[0]
 assert len(d)==len(xs)*len(ys)*4
 for v in xs:
  for t in ys:
   z=d[(d[x]==v)&(d[y]==t)]['code'];assert len(set(z))==1
   k=int(z[0]);a.add_patch(Rectangle((v-dx/2,t-dy/2),dx,dy,fc=colors[k],ec='white',lw=.3))
   if j>2 or not k:a.text(v,t,'·' if not k else '$E_%d$'%k,ha='center',va='center',color=N if k in (0,3) else 'white',size=8.5)
 a.set(xlim=(xs[0]-dx/2,xs[-1]+dx/2),ylim=(ys[0]-dy/2,ys[-1]+dy/2),xticks=xs,yticks=ys)
 a.spines['bottom'].set_visible(False);a.spines['left'].set_visible(False)
def keys(ks):
 f.legend([Rectangle((0,0),1,1,fc=colors[k]) for k in ks],['Unassigned' if not k else '$E_%d$'%k for k in ks],loc='upper center',ncol=len(ks),bbox_to_anchor=(.5,1.02),handlelength=1.3,columnspacing=1.7)
start(117);keys([0,2,3,6,7])
for i in range(2):
 a=panel(i,13+i*80,18,64,39,[r'Baseline return   $E_u=200$',r'High return   $E_u=900$'][i]);heat(a,i+1,'fp','u2')
 a.set(xticks=[0,30,50,80,110,140],yticks=np.arange(0,1.01,.2),xlabel=r'Penalty  $f_p$',ylabel=r'Effectiveness  $u_2$')
 for v in ([80] if not i else [50,80]):a.axvline(v,color=N,lw=.85,ls='--')
 if i:
  a.hlines(22/51,80,145,color=N,ls='--',lw=.8);a.text(133,.48,'22/51',color='white',ha='right',size=8)
 for x,y,k in ([(34,.5,3),(110,.5,7)] if not i else [(20,.5,2),(110,.75,7),(110,.15,6)]):a.text(x,y,'$E_%d$'%k,ha='center',va='center',color=N if k==3 else 'white',size=13)
a=panel(2,13,79,88,24,'IIa   Change in platform verification by joint initial state')
d=S[S['setID']==2];v=d['a'];u=np.array([.3,.1,.5,.7]);delta=v-u
assert np.allclose(v,[.313068,.107632,.515200,.706544],atol=5e-7,rtol=0)
a.set(yticks=[],ylim=(-.5,3.5),xlim=(0,.017),xlabel=r'Change in share   $\alpha(100)-\alpha(0)$',xticks=[0,.004,.008,.012,.016]);a.spines['left'].set_visible(False)
for m in range(4):
 a.plot([0,delta[m]],[3-m]*2,color='#94b9d7',lw=2);a.scatter(delta[m],3-m,color=B,s=30,zorder=5)
 text(107,82+m*6,['0.3, 0.5, 0.4','0.1, 0.3, 0.2','0.5, 0.5, 0.5','0.7, 0.7, 0.6'][m],z=8.4);text(140,82+m*6,'%.6f'%v[m],B,8.6,'bold')
text(107,76,r'Joint start',z=8);text(140,76,r'$\alpha(100)$',z=8)
save(6)
start(70);keys([0,1,2,3,7])
for i in range(2):
 a=panel(i,[14,115][i],18,[87,42][i],39,['Verification cost and illicit return','Reporting incentives'][i])
 heat(a,i+3,*[('Eu','Cp2'),('fu','Cu')][i]);a.set(xlabel=[r'Illicit return  $E_u$',r'Compensation  $f_u$'][i],ylabel=[r'Verification cost  $C_{p2}$',r'Reporting cost  $C_u$'][i])
save(7)