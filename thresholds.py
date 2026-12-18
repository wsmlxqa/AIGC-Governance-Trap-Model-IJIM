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
N='#18354d';R='#8c3d12';B='#455769';G='#164e70';P='#59477d';Y='#f3c264';L='#e5ecf1'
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
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.lines import Line2D
from fractions import Fraction
import csv
rose='#f6e3d5';mint='#d9eaf1';lav='#e6e3f7'
def axat(x,y,w,h):return f.add_axes([x/160,1-(y+h)/H,w/160,h/H])
def head(x,y,k,t):
 text(x,y,k,N,11,'bold');text(x+6,y,t,N,9.6,'bold')
def note(a,x,y,t,c=N,sz=8.4):
 a.text(x,y,t,color=c,ha='center',va='center',size=sz,weight='bold',linespacing=1.22)
def point(a,x,y,c=N,m='o'):
 a.scatter(x,y,s=32,marker=m,fc=c,ec='white',lw=.95,zorder=6,clip_on=False)
def tag(a,x,y,t,c=N):
 a.text(x,y,t,ha='center',va='center',color=c,bbox=dict(fc='white',ec='none',pad=1.2),fontsize=8.2)
def field(a,x,y,z,step):
 cmap=LinearSegmentedColormap.from_list('gain',['#df9367',rose,'#f7f7f5',mint,'#79aec9'])
 a.contourf(x,y,z,levels=np.arange(-6,7)*step,cmap=cmap,extend='both')
 lines=a.contour(x,y,z,levels=np.array([-4,-2,2,4])*step,colors=[R,R,G,G],linewidths=.58,linestyles=['dashed','dashed','solid','solid'])
 a.clabel(lines,fmt=lambda v:('%+d'%v).replace('-','−'),manual=([(12,.27),(38,.4),(96,.47),(119,.7)] if step==15 else [(1094,.072),(988,.245),(460,.57),(646,.836)]),inline=True,fontsize=7.5,inline_spacing=2)
 a.contour(x,y,z,levels=[0],colors=[N],linewidths=1.8)
 a.tick_params(pad=2)
def key(x,y,fc,edge,label):
 f.add_artist(Rectangle((x/160,1-(y+1.6)/H),5/160,3.2/H,fc=fc,ec=edge,lw=.7,transform=f.transFigure))
 text(x+7,y,label,N,8.3)
start(136)
key(7,4,mint,G,'Positive payoff gap (+)')
key(61,4,rose,R,'Negative payoff gap (−)')
f.add_artist(Line2D([117/160,124/160],[1-4/H]*2,c=N,lw=1.8,transform=f.transFigure))
text(126,4,'Zero gap',N,8.3)
text(80,10,'In A and B, darker shading indicates a larger absolute payoff gap within each panel.',N,8,align='center')
head(1,17,'A','When is verification worthwhile?');head(81,17,'B','When is compliance worthwhile?')
a=axat(14,29,61,45);b=axat(94,29,62,45)
x,y=np.meshgrid(np.linspace(0,140,141),np.linspace(0,1,101))
field(a,x,y,x-80+30*y,15)
a.set(xticks=[0,25,50,80,110,140],yticks=[0,.25,.5,.75,1],xlabel=r'Platform penalty  $f_p$',ylabel=r'Report exposure  $\gamma(1-\beta)$')
a.plot([50,50,80],[1,0,0],c=N,ls=':',lw=.95)
point(a,50,1);point(a,80,0)
note(a,34,.92,r'$E_2$  50');note(a,91,.08,r'$E_7$  80')
note(a,16,.68,'Passive',R);note(a,99,.80,'Verify',G)
a.annotate('',(80,1.09),(50,1.09),annotation_clip=False,arrowprops=dict(arrowstyle='<->',lw=1,color=N,shrinkA=0,shrinkB=0))
note(a,65,1.16,r'$R_{p2}=30$')
x,y=np.meshgrid(np.linspace(0,1200,301),np.linspace(0,1,201))
field(b,x,y,140-.4*x+y*(.4*x+150),60)
b.set(xticks=[0,200,500,700,900,1200],yticks=[0,.25,.5,.75,1],xlabel=r'Illicit return  $E_u$',ylabel=r'Verification effectiveness  $u_2$')
b.plot([200,200],[0,1],ls='--',c=B,lw=1.15)
b.plot([0,900,900],[22/51,22/51,0],c=N,lw=.85,ls=':')
point(b,900,22/51);tag(b,660,.43,'22/51')
note(b,595,.703,'Comply',G);note(b,1060,.355,'Violate',R)
note(b,200,1.09,'Baseline',B,8);note(b,900,1.09,'High return',N,8)
head(1,92,'C','Incentives across high-return scenarios')
text(158,92,r'$E_u=900$',N,9,'normal','right')
for x0,t in zip([9,30,50,78,110,142],['Case',r'$f_p$',r'$u_2$',r'$\Delta_P$ at $E_2$',r'$\Delta_P$ at $E_7$',r'$\Delta_B$ at $E_7$']):
 text(x0,101,t,N,8.5,'bold','center')
for i,case in enumerate(['H','HP','HV','HPV']):
 row=S[(S['setID']==7+i)&(S['startID']==1)][0];fp,u=row['fp'],row['u2']
 assert row['Eu']==900 and (fp,u)==[(30,.4),(120,.4),(30,.5),(120,.5)][i]
 y=108+i*7.4
 for x0,t in zip([9,30,50],[case,'%d'%fp,'%.1f'%u]):text(x0,y,t,N,8.7,'bold' if x0==9 else 'normal','center')
 for x0,v0 in zip([78,110,142],[fp-50,fp-80,-220+510*u]):
  c=G if v0>0 else R
  f.add_artist(Rectangle(((x0-15.65)/160,1-(y+3.4)/H),31.3/160,6.8/H,fc=mint if v0>0 else rose,transform=f.transFigure))
  text(x0,y,('%+d'%round(v0)).replace('-','−'),c,9,'bold','center')
save(5)
start(157)
head(1,4,'A','When does compliance lose its advantage?')
head(82,4,'B','What can reports change?')
a=axat(20,20,55,34);b=axat(98,20,58,34)
for i,(m,q,name) in enumerate([(200,.24,'HP'),(255,.24,'HP'),(215,.2,'HPV')]):
 v=m/q
 assert np.isclose(v,[2500/3,1062.5,1075][i])
 y=2-i
 a.plot([700,v],[y,y],lw=8,c=mint,solid_capstyle='butt');a.plot([v,1150],[y,y],lw=8,c=rose,solid_capstyle='butt')
 point(a,v,y);note(a,v,y+.32,['833.33','1062.5','1075'][i],N,8)
a.set(xlim=(700,1150),ylim=(-.42,2.65),yticks=[2,1,0],xticks=[700,800,900,1000,1100],xlabel=r'Illicit return  $E_u$')
a.set_yticklabels([r'HP  $\gamma=0$',r'HP  $\gamma=1$',r'HPV  $\gamma=0$'],size=7.6)
note(a,777,3.1,'Compliance',G);note(a,1079,3.1,'Violation',R)
a.spines['left'].set_visible(False);a.tick_params(axis='y',length=0)
rows=list(csv.DictReader(open('Data/settlement.csv')))
for i,row in enumerate(rows):
 r=float(Fraction(row['rho']));l=float(row['no_report_gain']);h=float(row['full_report_gain'])
 assert np.allclose([l,h],[35-180*r,85-180*r])
 b.plot([l,h],[6-i]*2,color='#a7b6c8',lw=2)
 point(b,l,6-i,N);point(b,h,6-i,N,'D')
b.axvline(0,color=N,ls=':',lw=1,zorder=0);b.set(yticks=range(7),xlim=(-158,98),ylim=(-.5,6.5),xlabel=r'Compliance gain  $\Delta_B^\rho$',xticks=[-150,-100,-50,0,50])
b.set_yticklabels([r['rho'] for r in rows[::-1]])
b.set_ylabel(r'Secured share  $\rho$',labelpad=1)
note(b,-87,3,r'$-1$ to $+49$',N,7.5)
for x0,c,m,t in [(-120,N,'o',r'$\gamma=0$'),(-8,N,'D',r'$\gamma=1$')]:
 point(b,x0,7.36,c,m);note(b,x0+32,7.36,t,c)
head(1,72,'C','How much reporting is needed for compliance?')
text(158,72,r'$E_u=900,\ \alpha=1$',align='right')
key(2,80,mint,G,'Gain at all reporting rates')
key(57,80,'#c9c1de',P,r'Positive gain if $\gamma>\gamma^*$')
key(107,80,rose,R,'No positive compliance gain')
text(80,87,r'Darker purple indicates a higher reporting threshold $\gamma^*$. The dashed line marks $u_2=0.5$.',N,8,align='center')
a=axat(14,96,142,47)
r=np.linspace(0,1,2001)
def border(g):
 u=(220-75*g)/(510-360*r-50*g)
 assert np.allclose(-220+u*(510-360*r)+g*(75-50*u),0)
 return u
lo,hi=border(1),border(0)
a.fill_between(r,hi,2,color=mint);a.fill_between(r,0,lo,color=rose)
for i in range(4):a.fill_between(r,border(i/4),border((i+1)/4),color=['#ece9f3','#dcd6eb','#bdb4d8','#998cbd'][i])
for i in range(5):a.plot(r,border(i/4),c=[G,P,P,P,R][i],lw=1.45 if i in [0,4] else .55)
a.set(xlim=(0,1),ylim=(0,1),xlabel=r'Share secured before verification  $\rho$',ylabel=r'Verification effectiveness  $u_2$',yticks=[0,.25,.5,.75,1])
a.axhline(.5,c=N,lw=.95,ls=(0,(4,2)))
for x0,l in [(7/36,'7/36'),(17/36,'17/36')]:
 a.plot([x0,x0],[0,.5],ls=':',lw=.85,c=N);point(a,x0,.5);tag(a,x0,.115,l)
note(a,.221,.815,'Compliance without reporting',G)
note(a,.754,.235,'Even universal reporting falls short',R)
for g,y in [(.25,.92),(.5,.80),(.75,.68)]:
 x=.7;v=(220-75*g)/(510-360*x-50*g)
 a.scatter(x,v,c=P,s=9,zorder=6);a.annotate(r'$\gamma^*=%g$'%g,(x,v),(.94,y),ha='center',va='center',fontsize=8,color=N,bbox=dict(fc='white',ec='none',pad=.8),arrowprops=dict(arrowstyle='-',lw=.7,color=N))
save(8)
for n in [names[2],names[5]]:
 im=Image.open('preview/'+n+'.png');im.thumbnail((790,740));im.save('preview/'+n+'-small.png')



