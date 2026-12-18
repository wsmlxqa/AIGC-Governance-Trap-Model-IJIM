# Who shirks, who reports, who profits? Unraveling the user-led content governance trap in the AI-generated short-video ecosystem

Replication materials for a theoretical study. All observations are simulated. The inputs are illustrative payoff units per encounter. Screening and verification effectiveness are dimensionless. No platform-level estimates or individual records are used.

## Run from the repository root

Tested with MATLAB R2023b and Python 3.9.7 on Windows. Use a virtual environment and run the commands in order. MATLAB must be on PATH. Alternatively, open Code in MATLAB, run run_revision, then return to the repository root for Python.

    python -m pip install -r requirements.txt
    matlab -batch "cd('Code'); run_revision"
    python reproduce.py

The MATLAB step overwrites the numerical CSV files. To check the archived data and redraw all figures without MATLAB, omit that step. Python checks the payoff cells, eigenvalues, trajectories, grid counts and settlement identities before completing the plots. Look for "All checks passed." and "Figures 1 to 8 and F.1 complete." See verification.txt for reference output. Font substitution can affect label spacing.

## What to reproduce

Figures contains the publication PDFs. Data contains the following numerical inputs. The three strategy shares a, b, g denote additional verification, compliant production and reporting. The four starts in order are (0.3,0.5,0.4), (0.1,0.3,0.2), (0.5,0.5,0.5), (0.7,0.7,0.6). The first is the reference. Set IDs 1 to 12 correspond to I, IIa, IIb, III, P, V, H, HP, HV, HPV, L and Q.

|Figure and PDF stem|Source|Inputs or interpretation|
|---|---|---|
|1 regulation_model|Code/redraw_figure1.py|Actors and sequence of checks|
|2 phase_diagram|Code/mechanism.py --only 2|Analytical zero-gain surfaces|
|3 scenario_trajectories|plot.py|paths.csv, sets 1 to 4|
|4 high_return_dynamics|plot.py|paths.csv, sets 7 to 10. E magnifies HP at 96 to 100. HP_ranges.csv summarizes the final ten time units|
|5 governance_thresholds|thresholds.py|Analytical payoff margins|
|6 parameter_sensitivity|grids.py|grid1.csv, grid2.csv and IIa in scenarios.csv|
|7 additional_sensitivity|grids.py|grid3.csv and grid4.csv|
|8 policy_framework|Code/full_chain_framework.py|Proposed governance design|
|F.1 settlement_timing|thresholds.py and Code/settlement.py|Analytical extension and settlement.csv checkpoints|

Tables 1 to 3 provide compact notation for the parameters, eight payoffs and corner eigenvalues. In Table 2 C/V denote compliance/violation and R/S denote reporting/silence. P=-Cp1-Cp2, N=-Cp1-fp, A=(1-u1)Eu, A'=(1-u2)A, F=Cb+u2 fb2, L=(1-u1)Vd and L'=(1-u2)L. In Table 3 p=fp-Cp2, D=Em+Cb-A, B=Rb+fb1, S=D+u2(A+fb1+fb2), T=S+B-u2 fb1 and Z=(1-u2)fu-Cu. Table4.csv expands the main scenarios to all twelve rows in Table E.5. These tables are reference transcriptions. Code/run_revision.m specifies the simulation inputs.

## Numerical checks

MATLAB ode45 integrates log odds to 100 with relative and absolute tolerances 1e-8 and 1e-10. scenarios.csv contains all 48 endpoints. long.csv extends the twelve reference runs and three additional HP starts to 200 at 1e-10 and 1e-12. trajectories.csv includes the sampled paths. Code/check.py separately solves the twelve reference runs using SciPy DOP853. Maximum absolute endpoint difference was below 4e-7.

Code k designates corner E_k only if all 201 equally spaced samples in the last tenth are within 1e-6 in maximum norm, terminal speed in maximum norm is below 1e-6 and every corner eigenvalue is below -1e-9. Code 0 means unassigned, including the IIa stationary edge and HP. It implies no particular attractor. Reference codes are 3, 0, 7, 7, 7, 3, 2, 0, 2, 7, 6, 3. The four grids have 165, 165, 54 and 18 cells per start. Each cell has the same classification across the four tested starts. This finite check does not establish global stability.
