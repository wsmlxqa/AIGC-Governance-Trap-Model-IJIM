"""Rebuild the vector diagrams, indifference surfaces and sensitivity plates.
All parameter values are in the paper's payoff units. Coordinates are in mm.
The line illustrations below use only geometric primitives.
"""
import argparse,csv
from pathlib import Path
from fractions import Fraction
import numpy as np
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import patches as pt
from matplotlib.colors import to_rgb
from matplotlib.ticker import MaxNLocator
p=argparse.ArgumentParser()
p.add_argument('--cn',action='store_true')
p.add_argument('--print',dest='press',action='store_true')
p.add_argument('--out',type=Path)
p.add_argument('--only',default='12689')
opt=p.parse_args()
root=Path(__file__).resolve().parent.parent
out=opt.out or root/('Figures_ZH' if opt.cn else 'Figures')
out.mkdir(exist_ok=True,parents=True)
def tr(x,y):return y if opt.cn else x
navy='#152D46';slate='#435971';grid='#D9E2EA';ash='#7F93A5';white='#FFFFFF'
red='#C62F56';blue='#166DD0';jade='#008368';gold='#B2680D';violet='#6655B2';cyan='#26BCD7'
mpl.rcParams.update({'font.family':'sans-serif','font.sans-serif':(['Microsoft YaHei','Noto Sans CJK SC','SimHei'] if opt.cn else [])+['Arial','Liberation Sans','DejaVu Sans'],
 'text.color':navy,'axes.labelcolor':navy,'axes.edgecolor':ash,'axes.spines.top':False,'axes.spines.right':False,
 'axes.linewidth':.6,'axes.axisbelow':True,'grid.color':grid,'grid.linestyle':(0,(2.5,2.5)),'grid.linewidth':.45,
 'xtick.color':slate,'ytick.color':slate,'xtick.major.size':2,'ytick.major.size':2,'xtick.major.width':.5,'ytick.major.width':.5,
 'font.size':8,'xtick.labelsize':7.4,'ytick.labelsize':7.4,'axes.labelsize':8.2,
 'legend.frameon':False,'pdf.fonttype':42,'svg.fonttype':'none','mathtext.fontset':'dejavusans',
 'lines.solid_capstyle':'round','lines.dash_capstyle':'round','savefig.facecolor':'white'})
def data(n):return np.genfromtxt(root/'Data'/(n+'.csv'),delimiter=',',names=True)
def sheet(h):
 global f,ax,H
 H=h
 f=plt.figure(figsize=(183/25.4,h/25.4))
 ax=f.add_axes([0,0,1,1],xlim=(0,183),ylim=(h,0))
 ax.axis('off')
def save(n):
 for ext in (['pdf','png','svg','tiff'] if opt.press else ['pdf','png']):
  f.savefig(out/('fig%d.'%n+ext),dpi=600 if ext=='tiff' else 350,**({'pil_kwargs':{'compression':'tiff_lzw'}} if ext=='tiff' else {}))
 plt.close(f)
def mix(c,t,c2=white):return np.array(to_rgb(c))*(1-t)+np.array(to_rgb(c2))*t
def block(x,y,w,h,c,r=0,ec='none',lw=.7,z=1):
 ax.add_patch(pt.FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0,rounding_size='+str(r),fc=c,ec=ec,lw=lw,zorder=z))
def text(x,y,s,size=8,c=navy,b=False,align='center',**kw):
 ax.text(x,y,s,ha=align,va='center',fontsize=size,weight='bold' if b else 'normal',color=c,zorder=12,linespacing=1.21,**kw)
def path(xy,c=navy,lw=.8,ls='-',z=3):
 ax.plot(*zip(*xy),c=c,lw=lw,ls=ls,zorder=z,solid_joinstyle='round')
def poly(xy,c,ec='none',lw=.6,z=3):
 ax.add_patch(pt.Polygon(xy,fc=c,ec=ec,lw=lw,joinstyle='round',zorder=z))
def dot(x,y,r,c,ec='none',lw=.6,z=4):
 ax.add_patch(pt.Circle((x,y),r,fc=c,ec=ec,lw=lw,zorder=z))
def arrow(xy,c=navy,ls='-',s=1):
 a,b=np.array(xy[-2:]);v=b-a;v=v/np.linalg.norm(v);u=v[::-1]*[-1,1]
 path(xy[:-1]+[b-1.3*s*v],c,1.18*s,ls)
 poly([b,b+s*(-3*v+1.25*u),b+s*(-2.5*v),b+s*(-3*v-1.25*u)],c)
def icon(name,x,y,r,c):
 # common 20-unit drawing grid
 k=r/10
 def at(a,b):return (x+a*k,y+b*k)
 def line(points,col=navy,w=1):path([at(*a) for a in points],col,w*k,z=7)
 def shape(points,col,edge='none',w=.9):poly([at(*a) for a in points],col,edge,w*k,7)
 def circ(a,b,d,col,edge='none',w=.9):dot(*at(a,b),k*d,col,edge,w*k,7)
 def box(a,b,w,h,col,rad=0,edge='none',lw=.95):block(*at(a,b),w*k,h*k,col,rad*k,edge,lw*k,7)
 pale=mix(c,.78);mid=mix(c,.39)
 if name=='institution':
  shape([(-9,-4),(0,-9),(9,-4)],c,navy)
  circ(0,-5.9,.87,white)
  box(-8,-3.5,16,1.3,navy,.3)
  for a in (-6,-2,2,6):
   box(a-1,-1.6,2,7,pale,.3,navy)
   box(a,-1.4,.7,6.5,mid)
  box(-8,5.8,16,1.3,c,.3,navy)
  box(-9,7.6,18,1.3,navy,.3)
 elif name=='video':
  for j in (-1,1):
   for i in range(-2,3):
    t=abs(i)*.65
    line([(j*4,i*2),(j*6,i*2),(j*7,i*(2+t)),(j*9,i*(2+t))],c,.95)
    circ(j*9,i*(2+t),.61,white,c)
  box(-5.4,-8.9,10.8,17.8,navy,1.8)
  box(-4.6,-7,9.2,13,c,1)
  for i,h in enumerate([1,2,1.5,3,2,1,2.2,1]):
   line([(i-3.5,4),(i-3.5,4-h)],cyan,.85)
  circ(0,-2,3.55,white)
  shape([(-1.1,-4),(-1.1,0),(2.1,-2)],c)
  line([(-1.3,-7.9),(1.3,-7.9)],white,.8)
  line([(-1.3,7.4),(1.3,7.4)],white,.95)
 elif name=='users':
  for j,t,col in [(-5,-2,pale),(5,-2,mid),(0,1.1,c)]:
   box(j-4,t+.4,8,6.9,col,2.85,navy)
   circ(j,t-2.6,2.9,col,navy)
   line([(j-2,t+4),(j-2,t+6.9)],white,.9)
   line([(j+2,t+4),(j+2,t+6.9)],white,.9)
 elif name=='creator':
  for i in range(0,360,45):
   u=np.radians(i);a,b=np.cos(u),np.sin(u)
   circ(5.9*a,5.9*b,3.25,pale,navy)
  circ(0,0,7.85,pale)
  for a in (-1,1):
   for b in (-1,1):
    line([(a*1.5,b*3),(a*1.5,b*5),(a*3,b*6.5)],c)
    line([(a*3,b*1.5),(a*5,b*1.5),(a*6.5,b*3)],c)
    circ(a*3,b*6.5,.66,white,c);circ(a*6.5,b*3,.66,white,c)
  line([(0,-8.7),(0,8.7)],navy,.9)
  box(-3.7,-3.7,7.4,7.4,c,1,navy)
  shape([(-1.15,-2.15),(-1.15,2.15),(2.3,0)],white)
 elif name=='audit':
  box(-8,-8,12,16,pale,1.3,navy)
  for i in [-5,-2,1]:line([(-5.6,i),(1,i)],c,1.6)
  line([(4,4),(8.5,8.5)],navy,4.2)
  circ(2,2,5,white,navy,1.9)
  line([(-.5,2),(1.3,3.8),(4.5,0)],c,2)
 elif name=='money':
  for i in [4,0,-4]:
   box(-8,i-1.5,12,5,mid,1,navy,1.3)
   line([(-6,i),(-3,i)],white,1.5)
  circ(3,2,6.6,c,navy,1.4)
  line([(3,-2),(3,2.3),(6,4)],white,1.9)
 elif name=='shield':
  shape([(-8,-6),(0,-9),(8,-6),(7,3),(4,6),(0,9),(-4,6),(-7,3)],c,navy,1.4)
  shape([(0,-8),(7,-5),(6,3),(0,8)],mid)
  line([(-4,0),(-1,3),(4,-3)],white,2.4)
 elif name=='record':
  for v in [4,0,-4]:
   box(-8,v-3,16,6,c,2,white,1.6)
   circ(-5,v,.82,white)
   line([(0,v),(5,v)],pale,1.8)
 elif name=='plot':
  for i,h in enumerate([4,7,5,9]):box(i*4.5-8,7-h,3,h,mid,.4)
  line([(-9,8),(9,8)],navy,1.45)
  line([(-7,-1),(-2,-5),(2,-3),(7,-8)],c,2)
  for a,b in [(-7,-1),(-2,-5),(2,-3),(7,-8)]:circ(a,b,1,white,navy)
 elif name=='report':
  box(-9,-7,18,12,c,3,navy,1.3)
  shape([(-6,4),(-6,9),(0,4)],c)
  line([(0,-4.5),(0,-1.3)],white,2.5)
  circ(0,1.6,.9,white)
def overview():
 sheet(110)
 # institutional layer
 block(1,1,181,22,mix(navy,.955),2)
 icon('institution',16,12,9,slate)
 text(31,8.7,tr('Regulator','监管部门'),10,navy,True,'left')
 text(31,15.3,tr('Sets the review obligation','设定核验义务'),8,slate,False,'left')
 path([(78,4),(78,20)],mix(navy,.76),.65)
 icon('shield',91.5,12,8,red)
 text(104,8.7,tr('Process penalty','程序性处罚')+r'   $f_p$',9.2,red,True,'left')
 text(104,15.3,tr('Applies if additional review is omitted','平台未开展追加核验即承担处罚'),8,navy,False,'left')
 arrow([(91.5,23),(91.5,30)],red)
 for x,c,n,lab,sub in [(23,blue,'creator',tr('Creator','创作者')+r'  $\beta$',tr('Comply or violate','合规或违规')),(91.5,red,'video',tr('Platform','平台')+r'  $\alpha$',tr('Add review or rely on screening','追加核验或仅初筛')),(160,jade,'users',tr('Users','用户')+r'  $\gamma$',tr('Report or abstain','举报或不举报'))]:
  dot(x,44,13.6,mix(c,.92));icon(n,x,44,12.4,c)
  text(x,62,lab,10,c,True);text(x,68,sub,8.2)
 for x,t,s in [(57.25,tr('Synthetic clip','合成短视频'),tr('Initial screen','初筛')+r'  $u_1$'),(125.75,tr('Distribution','内容分发'),tr('Additional check','追加核验')+r'  $u_2$')]:
  arrow([(x-19,44),(x+19,44)],slate)
  text(x,39,t,8.3,navy,True);text(x,49,s,7.8,slate)
 arrow([(88,73),(88,83),(27,83),(27,73)],blue)
 arrow([(156,73),(156,83),(95,83),(95,73)],jade,(0,(3,2)))
 arrow([(164,73),(164,101),(19,101),(19,73)],jade,(0,(3,2)))
 text(57,78,tr('Detected violation','查实违规'),8.3,blue,True)
 text(125,78,tr('Report under passive review','被动治理下的有效举报'),8.3,jade,True)
 text(57,88,tr('Lost earnings and sanctions','收入损失与处罚'),8)
 text(125,88,tr('Platform loss','平台损失')+r'  $R_{p2}$',8)
 text(91.5,96,tr('Reported violation','举报查实')+r'    $R_b + f_{b1}$',8.5,jade,True)
 text(91.5,106,tr('A shared sanction is counted once if both channels identify the violation.','若两个渠道均查实违规，同一项处罚只计一次。'),8,slate)
 save(1)

def surfaces():
 d=data('grid2')
 r=d[(d['fp']==70)&np.isclose(d['u2'],.6)]
 assert len(r)==4 and all(np.allclose(r[n],v) for n,v in zip(['Eu','Cp2','Cu','fu','u1','fb2'],[900,80,5,20,.6,100]))
 def gains(a,b,g):
  return [-10+30*g*(1-b),-220+306*a+g*(75-30*a),20*(1-.6*a)*(1-b)-5]
 def coords(i,t,s):
  if i==0:return (s,2*t/3,1/(3-2*t))
  if i==1:return ((220-75*t)/(306-30*t),s,t)
  return (t,1-.25/(1-.6*t),s)
 sheet(78)
 for i,(x,c,title,eq,cond) in enumerate([
  (31,red,tr('Platform review','平台核验'),r'$\Delta_P=0$',r'$\gamma(1-\beta)>1/3$'),
  (91.5,blue,tr('Creator compliance','创作者合规'),r'$\Delta_B=0$',r'$\alpha>(220-75\gamma)/(306-30\gamma)$'),
  (152,jade,tr('User reporting','用户举报'),r'$\Delta_U=0$',r'$\beta<1-1/[4(1-0.6\alpha)]$')]):
  if i:path([(x-30.25,2),(x-30.25,76)],grid,.6)
  text(x-27,4,'ABC'[i],10.5,c,True,'left')
  text(x+2,4,title,9.5,navy,True)
  def project(a,b,g):return (x-8+31*a-15*b,44+11*b-31*g)
  def pt2(t,s):
   a,b,g=coords(i,t,s)
   assert abs(gains(a,b,g)[i])<1e-10
   return project(a,b,g)
  def edge(dim,t,s):
   return [project(*([j,t,s] if dim==0 else [t,j,s] if dim==1 else [t,s,j])) for j in (0,1)]
  poly([project(a,b,0) for a,b in [(0,0),(1,0),(1,1),(0,1)]],'#F2F6FA',z=1)
  for j in np.arange(.2,1,.2):
   path(edge(0,j,0),grid,.4);path(edge(1,j,0),grid,.4)
  for dim in range(3):path(edge(dim,0,0),ash,.7,(0,(3,3)))
  for j in range(72):
   t=j/72;v=(j+1)/72
   color=mix(c,.53*(1-t))
   poly([pt2(t,0),pt2(t,1),pt2(v,1),pt2(v,0)],color,color,.5)
  for s in np.arange(1,8)/8:
   path([pt2(t,s) for t in np.linspace(0,1,81)],mix(c,.72),.38)
   path([pt2(s,0),pt2(s,1)],mix(c,.72),.38)
  for s in [0,1]:
   path([pt2(t,s) for t in np.linspace(0,1,101)],mix(c,.3,navy),.95)
   path([pt2(s,0),pt2(s,1)],mix(c,.3,navy),.95)
  for dim in range(3):
   for t,s in [(0,1),(1,0),(1,1)]:path(edge(dim,t,s),navy,.82)
  for (a,b,g),dx,dy,lab in [((0,0,0),-2,-1,'0'),((1,0,0),2,1,'1'),((0,1,0),-2.2,0,'1'),((0,0,1),-2.5,0,'1'),((0,0,1),0,-3.3,r'$\gamma$'),((1,0,0),4,-1.8,r'$\alpha$'),((0,1,0),-2.2,4,r'$\beta$')]:
   X,Y=project(a,b,g);text(X+dx,Y+dy,lab,9 if '$' in lab else 7.3)
  # Arrows change only the focal share. Test their sign at each tail.
  for sign in (-1,1):
   q=1 if sign>0 else 0
   start=[[.25 if q else .63,.09 if q else .74,.88 if q else .32],
          [.92 if q else .2,.22 if q else .77,.47],
          [.10 if q else .96,.68 if q else .52,.42 if q else .67]][i]
   assert sign*gains(*start)[i]>0
   end=start.copy();end[i]+=sign*(.38 if i==1 else .26)
   path([project(*start),project(*end)],white,2.15)
   arrow([project(*start),project(*end)],navy,'-',.86)
  text(x,61.5,eq,9.2,c,True)
  text(x,68,[r'$\alpha$',r'$\beta$',r'$\gamma$'][i]+tr(' increases when',' 上升的条件'),8.2,slate)
  text(x,74,cond,8.5,navy)
 print("All three indifference surfaces verified.")
 save(2)
def framework():
 sheet(149)
 cols=[(24,jade,'creator','Creators','创作者'),(69,blue,'video','Platforms','平台'),(114,'#AC4261','users','Viewers','观众'),(159,violet,'institution','Regulators','监管部门')]
 for i,(x,col,name,en,zh) in enumerate(cols):
  dot(x,11,10,mix(col,.92))
  icon(name,x,11,10,col)
  icon(['record','audit','report','shield'][i],x+9,15,5,col)
  text(x,25,tr(en,zh),9.7,col,True)
  text(x,31,tr(['Document consent','Screen and verify','Flag suspected misuse','Audit review duties'][i],['留存授权凭证','初筛与追加核验','举报疑似滥用','核查履职情况'][i]),8)
  path([(x,35),(x,39)],col,1)
  dot(x,38,1,col)
 stages=[('Before release','发布前','record',['Scope of consent','Source and upload time','Initial screening result'],['授权用途与期限','素材来源与上传时间','初筛结果']),('During distribution','传播中','audit',['Independent exposure sample','First platform check','First user report'],['独立抽取曝光样本','平台首次核验时间','用户首次举报时间']),('After a sale','成交后','money',['Order and sale time','Commission settlement','Reversals and sanctions'],['订单与成交时间','佣金结算记录','撤销付款与处罚记录'])]
 for i,(x,col) in enumerate([(30.5,jade),(91.5,blue),(152.5,violet)]):
  en,zh,name,E,Z=stages[i]
  block(x-29,38,58,37,mix(col,.95),2,mix(col,.54))
  block(x-29,38,58,10,col,2);block(x-29,45,58,3,col)
  text(x,43,tr(en,zh),9.2,white,True)
  for j in range(3):
   y=53+j*8.3
   icon([['record','creator','shield'],['users','audit','report'],['video','money','institution']][i][j],x-23,y,3.8,col)
   text(x-17.7,y,tr(E[j],Z[j]),7.7,navy,False,'left')
  arrow([(x,75),(x,81)],col,'-',.86)
 block(1.5,81,180,10,navy,2)
 text(91.5,86,tr('Link records by clip and order ID','按视频与订单编号关联记录'),9.4,white,True)
 for x in [11,172]:
  for u in [-3,0,3]:dot(x+u,86,.85,cyan)
 text(4,98,tr('First effective check','首次有效核验'),8.5,navy,True,'left')
 text(178,98,tr('Commission status','佣金状态'),8.5,navy,True,'right')
 for j,col in enumerate([jade,violet]):
  y=106+10*j
  text(4,y,tr(['Before settlement','After settlement'][j],['早于结算','晚于结算'][j]),8.4,col,True,'left')
  arrow([(43,y),(128,y)],ash,'-',.8)
  for k,x in enumerate([57,108]):
   t=k^j
   block(x-12,y-3.6,24,7.2,[blue,violet][t],3,z=6)
   text(x,y,tr(['Verify','Settle'][t],['核验','结算'][t]),8,white,True)
  text(178,y,tr(['Can be withheld','Already secured'][j],['仍可扣留','已经锁定'][j]),8.4,col,True,'right')
 for j,(x,col) in enumerate([(30.5,jade),(91.5,blue),(152.5,violet)]):
  block(x-29,124,58,24,mix(col,.93),2)
  block(x-29,124,58,1,col)
  text(x,130,tr(['Residual return','Verification reach','Secured earnings'][j],['初筛后剩余收益','核验有效覆盖率','已锁定收入'][j]),8.8,col,True)
  text(x,140,[r'$A=(1-u_1)E_u$',r'$q=\alpha u_2$',r'$\rho A$'][j],12,navy)
 save(9)

def panel(x,y,w,h):
 return f.add_axes([x/183,1-(y+h)/H,w/183,h/H])
def tradeoff():
 sheet(147)
 for x,k,t in [(1,'A',tr('Returns from a violation','违规收益的影响')),(94,'B',tr('Payment before verification','核验前结算的影响'))]:
  text(x,4,k,10,navy,True,'left');text(x+6,4,t,9.3,navy,True,'left')
 a=panel(15,17,71,51);b=panel(109,17,71,51)
 for u in [a,b]:
  u.grid(True);u.axhline(0,color=navy,lw=.85);u.set_ylabel(tr('Compliance gain','合规收益差'))
  u.set_ylim(-70,100);u.set_yticks([-60,-30,0,30,60,90])
 # Alpha = 1 in both panels
 x=np.linspace(700,1150,451)
 a.axvspan(2500/3,1062.5,color='#FBE8CD',lw=0)
 for y,c,sty in [(200-.24*x,red,'-'),(255-.24*x,blue,'--'),(215-.2*x,jade,'-.')]:
  a.plot(x,y,c=c,ls=sty,lw=1.65)
 a.set(xlim=(700,1150),xticks=[700,800,900,1000,1100],xlabel=tr('Violation return','违规收益')+r'  $E_u$')
 for xx,yy,label,cc in [(2500/3,-42,'833.33',red),(1062.5,78,'1062.5',blue)]:
  a.vlines(xx,min(0,yy),max(0,yy),colors=cc,linestyles=':',lw=.95)
  a.scatter(xx,0,s=19,fc=white,ec=cc,lw=1.1,zorder=6)
  a.text(xx,yy,label,ha='center',va='center',color=cc,fontsize=8,bbox=dict(fc=white,ec='none',pad=1))
 t=np.linspace(0,.55,111)
 b.fill_between(t,35-180*t,85-180*t,color=mix(blue,.9))
 for y,c,sty in [(35-180*t,jade,'-.'),(85-180*t,violet,'--')]:b.plot(t,y,c=c,lw=1.6,ls=sty)
 b.set(xlim=(0,.55),xticks=[0,.1,.2,.3,.4,.5],xlabel=tr('Share secured before verification','核验前已锁定的收益比例')+r'  $\rho$')
 with (root/'Data/settlement.csv').open(encoding='utf8') as h:
  rows=list(csv.DictReader(h))
 for row in rows:
  r=float(Fraction(row['rho']))
  for key,base,c in [('no_report_gain',35,jade),('full_report_gain',85,violet)]:
   val=float(row[key]);assert abs(val-(base-180*r))<1e-9

 for v,y,c,lab in [(7/36,-43,jade,'7/36'),(17/36,60,violet,'17/36')]:
  b.vlines(v,0,y,colors=c,linestyles=':',lw=1.1)
  b.scatter(v,0,s=19,fc=white,ec=c,lw=1.1,zorder=6)
  b.text(v,y,lab,ha='center',va='center',color=c,fontsize=8,bbox=dict(fc=white,ec='none',pad=1))
 for x0,c,sty,lab in [(9,red,'-',r'HP, $\gamma=0$'),(36,blue,'--',r'HP, $\gamma=1$'),(63,jade,'-.',r'HPV, $\gamma=0$'),(115,jade,'-.',r'HPV, $\gamma=0$'),(146,violet,'--',r'HPV, $\gamma=1$')]:
  path([(x0,11),(x0+5.7,11)],c,1.55,sty)
  text(x0+7,11,lab,7.6,navy,False,'left')
 # Joint boundary in capacity and settlement timing, Eu=900.
 text(1,86,'C',10,navy,True,'left')
 text(7,86,tr('When can reports reverse the incentive to violate?','何时举报能够改变违规激励？'),9.25,navy,True,'left')
 d=panel(15,92,164,42)
 r=np.linspace(0,1,501)
 s0=220/(510-360*r);s1=145/(460-360*r)
 assert np.allclose(-220+s0*(510-360*r),0)
 assert np.allclose(-220+s1*(510-360*r)+75-50*s1,0)
 assert np.isclose(220/(510-360*7/36),.5) and np.isclose(145/(460-360*17/36),.5)
 d.set(xlim=(0,1),ylim=(0,1),xticks=np.arange(0,1.01,.1),yticks=np.arange(0,1.01,.25),
       xlabel=tr('Share secured before verification','核验前已锁定的收益比例')+r'  $\rho$',
       ylabel=tr('Capacity','核验能力')+r'  $u_2$')
 d.set_yticklabels(['0','0.25','0.5','0.75','1'])
 d.fill_between(r,0,np.minimum(s1,1),color=mix(red,.875),lw=0)
 d.fill_between(r,np.minimum(s1,1),np.minimum(s0,1),color=mix(blue,.86),lw=0)
 d.fill_between(r,np.minimum(s0,1),1,color=mix(jade,.84),lw=0)
 d.plot(r,s0,c=jade,lw=1.5,ls='-.');d.plot(r,s1,c=violet,lw=1.5,ls='--')
 d.axhline(.5,c=slate,lw=.9,ls=(0,(2,3)))
 for xx,cc in [(7/36,jade),(17/36,violet)]:
  d.scatter(xx,.5,fc=white,ec=cc,lw=1.1,s=24,zorder=5)
 for xx,yy,tt,cc in [(.21,.82,tr('Compliance pays without reports','无需举报，合规即有利'),jade),
                      (.60,.676,tr('Reports can tip the balance','举报可改变选择'),blue),
                      (.61,.22,tr('Even universal reporting falls short','全员举报仍不足以促成合规'),red)]:
  d.text(xx,yy,tt,rotation=12.7 if cc==blue else 0,fontsize=8.3,weight='bold',color=mix(cc,.35,navy),ha='center',va='center')
 save(6)
def grids():
 sheet(85)
 colors={0:'#E1E6ED',1:'#2E6FA7',2:'#A62E53',3:'#F3BF61',7:'#168571'}
 for j,(code,col) in enumerate(colors.items()):
  x=[29,61,85,109,133][j]
  block(x,1.5,4.1,3.7,col,.5)
  text(x+5.6,3.4,tr('Unassigned','未归类') if code==0 else r'$E_%s$'%code,8,navy,False,'left')
 for k,(x,w,s,xx,yy,xt,yt) in enumerate([
 (14,91,tr('Review costs and returns','核验成本与违规收益'),'Eu','Cp2',tr('Violation return','违规收益')+r'  $E_u$',tr('Review cost','核验成本')+r'  $C_{p2}$'),
 (124,56,tr('Costs and redress','举报成本与补偿'),'fu','Cu',tr('Redress','补偿')+r'  $f_u$',tr('Reporting cost','举报成本')+r'  $C_u$')]):
  text(x-13,12,'AB'[k],10,navy,True,'left');text(x-7,12,s,9.4,navy,True,'left')
  r=data('grid'+str(k+3))
  X,Y=np.unique(r[xx]),np.unique(r[yy]);u=panel(x,18,w,53)
  u.set(xlim=(-.5,len(X)-.5),ylim=(-.5,len(Y)-.5),xticks=np.arange(len(X)),yticks=np.arange(len(Y)),xlabel=xt,ylabel=yt)
  u.set_xticklabels(X.astype(int));u.set_yticklabels(Y.astype(int))
  u.tick_params(length=0,pad=3.5)
  for sp in u.spines.values():sp.set_visible(False)
  counts={}
  for i,a in enumerate(X):
   for j,b in enumerate(Y):
    v=r[(r[xx]==a)&(r[yy]==b)]
    assert set(v['startID'])=={1,2,3,4} and len(v)==4 and len(set(v['code']))==1
    c=int(v['code'][0]);counts[c]=counts.get(c,0)+1
    u.add_patch(pt.Rectangle((i-.5,j-.5),1,1,fc=colors[c],ec=white,lw=.85))
    u.text(i,j,r'$E_%d$'%c if c else r'$\circ$',ha='center',va='center',color=navy if c in (0,3) else white,fontsize=8.5)
  assert counts==[{0:24,2:5,3:4,7:21},{0:2,1:4,2:12}][k]
  print('Grid',k+3,counts)
 save(8)
if '1' in opt.only:overview()
if '2' in opt.only:surfaces()
if '6' in opt.only:tradeoff()
if '8' in opt.only:grids()
if '9' in opt.only:framework()
