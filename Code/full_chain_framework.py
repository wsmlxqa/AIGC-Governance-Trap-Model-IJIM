"""Draw the proposed full-chain governance framework as a vector figure."""
from pathlib import Path
import runpy
import sys

out = Path(__file__).resolve().parent.parent / 'Full_chain_framework'
out.mkdir(exist_ok=True)
sys.argv = ['mechanism.py', '--only', 'none', '--out', str(out)]
g = runpy.run_path(str(Path(__file__).with_name('mechanism.py')))
sheet, icon, text, block, arrow = [g[k] for k in ('sheet', 'icon', 'text', 'block', 'arrow')]
navy, blue, jade, violet, red, white = [g[k] for k in ('navy', 'blue', 'jade', 'violet', 'red', 'white')]
sheet(160)
fig = g['sheet'].__globals__['f']

def band(y, height, label, color):
    block(1.5, y, 24, height, color, 3)
    text(13.5, y + height/2, label, 8.3, white, True)
    block(28, y, 153, height, '#FAFCFF', 3, '#DCE5EF')

band(2, 29, 'GOVERNANCE\nACTORS', '#587CC9')
band(34, 34, 'DATA\nAND RECORDS', '#48A99D')
band(71, 37, 'TECHNICAL\nSUPPORT', '#4F8BD5')
band(111, 43, 'GOVERNANCE\nMEASURES', '#886ACA')

actors = [(45,'institution','Regulator',red), (82,'video','Platform',blue),
          (120,'creator','Creator',violet), (157,'users','Users',jade)]
for x, name, label, color in actors:
    icon(name, x, 13, 7, color)
    text(x, 24, label, 8, navy, True)
text(104, 29, 'Institutional oversight  |  platform and creator decisions  |  user reporting', 6.2, '#526882')

records = [
    ('Regulatory records', ['Applicable rules and duties','Review obligations and audits','Enforcement decisions']),
    ('Platform and creator records', ['Identity and consent records','Screening and verification logs','Distribution and settlement']),
    ('User and content records', ['Exposure and content samples','Complaints and reports','Redress and appeal records'])]
for i, (title, lines) in enumerate(records):
    x = 30 + i * 50
    color = [jade, blue, violet][i]
    block(x, 36, 48, 29, '#FFFFFF', 2, '#D6E3ED')
    block(x, 36, 48, 7, color, 2)
    text(x+24, 39.5, title, 6.9, white, True)
    for j, line in enumerate(lines):
        text(x+3, 47 + j*6, line, 6.5, navy, False, 'left')
    arrow([(x+24,65),(x+24,71)], color, ls=(0,(2,2)), s=.5)

text(104, 75.5, 'Connected information and evidence system', 8, navy, True)
tools = [(47,'audit','AI-assisted\ndetection'),(85,'plot','Data\nanalysis'),
         (123,'record','Evidence and\nprovenance'),(160,'shield','Secure data\ninfrastructure')]
for x,name,label in tools:
    block(x-17, 79, 34, 20, '#EDF3FA', 2)
    icon(name,x-10,89,5.4,blue)
    text(x-2,89,label,6.5,navy,False,'left')
text(104, 104, 'Human review, access controls, record quality and auditability', 6.7, '#526882')
for x in (54,104,154):
    arrow([(x,108),(x,112)], '#6B8FC2', s=.5)

stages=[('BEFORE RELEASE',jade,['Consent and qualification checks','Initial screening and risk warning']),
        ('DURING DISTRIBUTION',blue,['Additional verification','User reporting and evidence review']),
        ('AFTER DETECTION',violet,['Redress and appeals','Sanctions and accountability review'])]
for i,(title,color,lines) in enumerate(stages):
    x=30+i*50
    block(x,114,48,35,'#FFFFFF',2,'#D6E3ED')
    block(x,114,48,7,color,2)
    text(x+24,117.5,title,7,white,True)
    for j,line in enumerate(lines):
        text(x+24,128+j*9,line,6.6,navy)
text(104, 158, 'Proposed governance framework informed by the model', 7, '#526882')

for ext in ('pdf','svg','png','tiff'):
    options={'dpi':600} if ext in ('png','tiff') else {}
    if ext=='tiff': options['pil_kwargs']={'compression':'tiff_lzw'}
    fig.savefig(out/('policy_framework.'+ext),facecolor='white',**options)
