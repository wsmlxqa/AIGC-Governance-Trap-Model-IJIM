"""Figure 1: model-consistent governance mechanism, in editable vector form."""
from pathlib import Path
import runpy
import sys

output_dir = Path(__file__).resolve().parent.parent / 'Figure1_redrawn'
output_dir.mkdir(exist_ok=True)
sys.argv = ['mechanism.py', '--only', 'none', '--out', str(output_dir)]
g = runpy.run_path(str(Path(__file__).with_name('mechanism.py')))
sheet, icon, text, block, arrow, path, dot = [g[x] for x in ('sheet', 'icon', 'text', 'block', 'arrow', 'path', 'dot')]
base_text = text
def text(x, y, label, size=8, *args, **kwargs):
    return base_text(x, y, label, size * 1.27, *args, **kwargs)
navy, blue, jade, violet, red, slate, white = [g[x] for x in ('navy', 'blue', 'jade', 'violet', 'red', 'slate', 'white')]
sheet(135)
ax = g['sheet'].__globals__['ax']
fig = g['sheet'].__globals__['f']

# Four model actors. The regulator sets a fixed penalty outside the evolving game.
icon('creator', 19, 32, 9, violet)
icon('video', 92, 32, 9, blue)
icon('users', 164, 32, 9, jade)
icon('institution', 92, 112, 9, red)
text(19, 45, 'CREATOR', 8.1, violet, True)
text(92, 45, 'PLATFORM', 8.1, blue, True)
text(164, 45, 'USER', 8.1, jade, True)
text(92, 125, 'REGULATOR', 8.1, red, True)
text(92, 131, 'External, fixed policy', 6.5, slate)

block(1.5, 51, 35, 17, '#F2EFFA', 2, '#D9D2ED')
text(19, 56, r'Compliance  $\beta$', 6.8, navy)
text(19, 62.7, r'Violation  $(1-\beta)$', 6.8, navy)

block(64, 50, 56, 22, '#EEF4FD', 2, '#CBDCF5')
text(92, 55.2, r'Ex-ante screening  $u_1$', 7.0, navy)
text(92, 61.7, r'Proactive review  $u_2$', 6.6, navy)
text(92, 67.8, 'Passive: screening only', 6.6, navy)
text(92, 78, r'Proactive share  $\alpha$', 7.1, blue)

block(146, 51, 35, 17, '#EDF8F5', 2, '#C4E6DD')
text(163.5, 56, r'Report  $\gamma$', 6.7, navy)
text(163.5, 62.7, r'Abstain  $(1-\gamma)$', 6.8, navy)

# Content sequence and reporting feedback use separate channels and labels.
arrow([(30, 31), (77, 31)], blue, s=.8)
text(53, 25.5, 'AI-generated video', 7, slate)
arrow([(105, 31), (151, 31)], blue, s=.8)
text(128, 25.5, 'Distribution', 7, slate)
arrow([(151, 42), (106, 42)], jade, ls=(0, (3, 2)), s=.75)
text(128, 47.5, 'User report', 6.9, jade)

# Outcome paths are schematic. Terms correspond to expected payoff differences.
arrow([(76, 84), (30, 84), (30, 69)], blue, ls=(0, (3, 2)), s=.7)
text(53, 88, r'Platform sanctions  $f_{b2}$', 6.5, blue)
arrow([(163, 69), (163, 94), (19, 94), (19, 69)], jade, ls=(0, (2, 2)), s=.65)
text(49, 98, r'Creator losses  $f_{b1}+R_b$', 6.2, jade)
arrow([(154, 69), (154, 83), (109, 83), (109, 73)], jade, ls=(0, (2, 2)), s=.65)
text(141, 87, r'Passive platform loss  $R_{p2}$', 6.0, jade)
arrow([(92, 101), (92, 82)], red, s=.75)
text(97, 103, r'Omitted-review penalty  $f_p$', 6.5, red, align='left')

for ext in ('pdf', 'svg', 'png', 'tiff'):
    args = {'dpi': 600} if ext in ('png', 'tiff') else {}
    if ext == 'tiff':
        args['pil_kwargs'] = {'compression': 'tiff_lzw'}
    fig.savefig(output_dir / ('regulation_model.' + ext), facecolor='white', **args)
