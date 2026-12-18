"""Exact payoff comparisons for Appendix F. No simulation or fitted inputs."""
from pathlib import Path
from fractions import Fraction as F
import csv
data = Path(__file__).resolve().parent.parent
with (data / 'Tables' / 'Table4.csv').open(encoding='utf8') as f:
    case = next(row for row in csv.DictReader(f) if row['ID']=='HPV')
u,h,E,M,C,f,g,R = (F(case[j]) for j in ('u_2','u1','E_u','Em','Cb','fb1','fb2','Rb'))
A = (1-h)*E
S = M+C-(1-u)*A+u*(f+g)
r = R+(1-u)*f
def gain(a,y,rho):
    # Expected payoff of compliance minus violation from the four violation cells.
    secured = A*rho
    remaining = secured+(1-u)*(A-secured)
    vr = remaining-C-u*g-f-R
    vs = remaining-C-u*g-u*f
    nr = A-C-f-R
    ns = A-C
    return M-a*(y*vr+(1-y)*vs)-(1-a)*(y*nr+(1-y)*ns)
assert S/(u*A)==F(7,36)
assert gain(1,0,F(1,5))==-1 and gain(1,F(1,50),F(1,5))==0
assert F(case['f_p'])>F(case['Cp2'])
for x in range(11):
    for y in range(11):
        for z in range(11):
            a,b,rho=F(x,10),F(y,10),F(z,10)
            assert gain(a,b,rho)==gain(a,b,0)-a*u*rho*A
with (data/'Data'/'settlement.csv').open('w',newline='',encoding='utf8') as out:
    writer=csv.writer(out,lineterminator='\n')
    writer.writerow(['row','rho','secured','no_report_gain','full_report_gain','strict_E7','interior_reporting_cutoff'])
    for rho in [0,F(1,10),F(7,36),F(1,5),F(1,4),F(1,2),1]:
        z=gain(1,0,rho)
        assert z==S-u*rho*A
        writer.writerow(['HPV',str(rho),float(A*rho),float(z),float(z+r),int(z>0),str(-z/r) if z<0<z+r else 'NA'])
print('Settlement checks passed. 1331 exact identities. HPV break-even 7/36. Reporting cutoff 1/50 at rho=1/5.')
