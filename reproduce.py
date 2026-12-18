from pathlib import Path
import subprocess,sys,shutil
root=Path(__file__).resolve().parent
def run(*args):subprocess.run([sys.executable,*args],check=True,cwd=root)
for k in ['Figures','preview']:(root/k).mkdir(exist_ok=True)
for s in ['check','settlement','redraw_figure1','full_chain_framework']:run('Code/'+s+'.py')
run('Code/mechanism.py','--only','2')
for src,dst in [('Figures/fig2','phase_diagram'),('Full_chain_framework/policy_framework','policy_framework'),('Figure1_redrawn/regulation_model','regulation_model')]:
 shutil.copyfile(root/(src+'.pdf'),root/'Figures'/(dst+'.pdf'))
for n in ['plot','thresholds','grids']:run(n+'.py')
print('Figures 1 to 8 and F.1 complete.')
