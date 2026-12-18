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
from itertools import product
from matplotlib.lines import Line2D
from matplotlib.collections import LineCollection
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.ticker import FixedLocator,FixedFormatter
from matplotlib.patches import Polygon
def axis(x,y,w,h):
 return f.add_axes([x/160,1-(y+h)/H,w/160,h/H])
def rule(x,y,w):
 f.add_artist(Line2D([x/160,(x+w)/160],[1-y/H]*2,transform=f.transFigure,color='#c3d1dc',lw=.65))
def project(a,b,g):
 return np.array([.66*a+.87*b,g-.38*a+.4*b])
def cube(x,y,d):
 ax=axis(x,y,36,39);ax.set(xlim=(-.2,1.68),ylim=(-.60,1.59));ax.axis('off');ax.set_aspect('equal')
 for i,color in enumerate(['#f3f6fb','#e6eef5','#eff4f8']):
  def plane(j,k):
   p=[j,k];p.insert(i,int(i==1));return project(*p)
  ax.add_patch(Polygon([plane(*p) for p in [(0,0),(1,0),(1,1),(0,1)]],fc=color,ec='none'))
  for v in [.25,.5,.75]:
   for p,q in [(plane(0,v),plane(1,v)),(plane(v,0),plane(v,1))]:
    ax.plot(*zip(p,q),lw=.36,c='#cedae4')
 for i in range(3):
  for j,k in product((0,1),repeat=2):
   p=[j,k];p.insert(i,0);u=project(*p);p[i]=1;v=project(*p)
   ax.plot(*zip(u,v),color='#889eb2' if j+k else '#465f78',lw=.55,ls='-' if j+k<2 else ':')
 for x1,y1,lab,c in [(.31,-.34,r'$\alpha$',R),(1.18,-.34,r'$\beta$',B),(-.11,.52,r'$\gamma$',G),(-.07,-.06,'0',N),(.66,-.50,'1',N),(1.63,.02,'1',N),(-.11,1.03,'1',N)]:
  ax.text(x1,y1,lab,ha='center',va='center',c=c,size=9 if '$' in lab else 6.8)
 p=project(d['a'],d['b'],d['g']).T
 ax.plot(*p.T,color='white',lw=3.5,zorder=4)
 ax.plot(*p.T,color='#34517a',lw=1.8,zorder=5)
 for t,m,fc,ec,r in [(0,'o','white',N,26),(.05,'D','#eeab32','white',27),(1,'o',N,'white',35)]:
  q=p[np.isclose(d['t'],t)][0];ax.scatter(*q,s=r,marker=m,fc=fc,ec=ec,lw=.95,zorder=6)
def traces(ax,d,late=False):
 t=d['t'];xx=t if late else np.log1p(t/.005)
 for k,c,ls in zip('abg',[R,B,G],['-',(0,(3.2,1.4)),(0,(1,1.5))]):
  ax.plot(xx,d[k],color=c,ls=ls,lw=1.42)
 ax.set(xlim=(xx[0],xx[-1]),ylim=(-.07,1.07),yticks=[0,.5,1]);ax.set_yticklabels(['0','.5','1'])
 ax.axhline(.5,lw=.55,c='#d1dce4',zorder=0)
 if not late:
  ax.set_xticks(np.log1p(np.array([0,.01,.05,.2,1])/.005),['0','.01','.05','.2','1'])
  ax.axvline(np.log(11),lw=.9,c='#dd9823',ls=':',zorder=0)
 else:ax.set_xticks([96,97,98,99,100])
 ax.tick_params(labelsize=7.6,pad=1.8)
 ax.set_xlabel(r'Model time  $t$',size=8,labelpad=1.3)
def plate(h):
 start(119+51*h)
 handles=[Line2D([],[],lw=1.7,c=c,ls=l,label=t) for c,l,t in [(R,'-',r'Platform verification  $\alpha$'),(B,'--',r'Creator compliance  $\beta$'),(G,':',r'User reporting  $\gamma$')]]
 handles.extend(Line2D([],[],ls='',marker=m,mfc=c,mec=N if c=='white' else 'white',ms=6,label='$t='+t+'$') for m,c,t in [('o','white','0'),('D','#eeab32','0.05'),('o',N,'1')])
 f.legend(handles=handles,loc='upper center',ncol=6,bbox_to_anchor=(.5,1.0),columnspacing=1.1,handletextpad=.4,handlelength=1.5,fontsize=8.1)
 for i,j in enumerate(([7,8,9,10] if h else [1,2,3,4])):
  x=1+(i%2)*81;y=14+54*(i//2)
  d=D[(D['setID']==j)&(D['t']<=1)]
  assert len(d)==651 and np.all(np.diff(d['t'])>0)
  s=S[(S['setID']==j)&(S['startID']==1)][0]
  title=(['H   High return','HP   Higher penalty','HV   Higher capacity','HPV   Joint intervention'] if h else ['I   Baseline','IIa   Penalty equals cost','IIb   High penalty','III   High penalty and capacity'])[i]
  rule(x,y-4.5,76)
  text(x,y,'ABCD'[i],N,11,'bold');text(x+6,y,title,N,9,'bold')
  lab='$E_%d$'%s['code'] if s['code'] else (r'$\alpha(100)=0.3131$' if j==2 else 'Unassigned')
  text(x+76,y,lab,{2:R,7:G,3:'#976004'}.get(s['code'],P),8.7,'bold','right')
  cube(x-1,y+4,d);traces(axis(x+40,y+7,35,28),d)
  text(x+16,y+44,r'$f_p=%d,\quad u_2=%.1f$'%(s['fp'],s['u2']),N,8,align='center')
 if h:
  rule(1,117,157);text(1,122,'E',N,11,'bold');text(7,122,'HP   Compliance and reporting under sustained verification',N,9,'bold')
  d=D[(D['setID']==8)&(D['t']>=96)]
  assert len(d)==8001 and np.allclose(d['a'],1)
  a=axis(12,129,89,29);traces(a,d,True);a.set_ylabel('Strategy share',size=8)
  b=axis(118,129,38,29);b.set(xlim=(-.05,1.05),ylim=(-.05,.86),xlabel=r'Compliance  $\beta$',ylabel=r'Reporting  $\gamma$',xticks=[0,.5,1],yticks=[0,.4,.8])
  b.tick_params(labelsize=7.4,pad=1.5);b.xaxis.labelpad=1;b.yaxis.labelpad=1
  b.axvline(7/12,c='#a3b4c4',lw=.7,ls=':');b.axhline(16/55,c='#a3b4c4',lw=.7,ls=':')
  b.scatter(7/12,16/55,c=N,marker='+',s=35)
  b.plot(d['b'],d['g'],c=P,lw=1.4)
  for v,w in [(.5,.75),(.5,.03),(.99,.4),(.01,.4)]:
   i=np.argmin((d['b']-v)**2+(d['g']-w)**2);p=np.array([d['b'][i],d['g'][i]]);q=np.array([d['b'][i+1],d['g'][i+1]])-p
   q=q/np.linalg.norm(q)*.065
   b.annotate('',p+q,p-q,arrowprops=dict(arrowstyle='-|>',color=P,lw=1.2,mutation_scale=10,shrinkA=0,shrinkB=0))
 save(3+h)
plate(0);plate(1)
