# Initial-Condition Response: Reproducibility Files

Companion materials for the manuscript:

**Initial-Condition Response for Separable Scalar Differential Equations:
Transit-Time Inversion, Identifiability, and Stability**

## Contents

- `reproduce.py` — regenerates the synthetic numerical examples and reports the RMSE values and comparison tables.
- `figures/` — figures used in the manuscript.

## Requirements

Python 3 with NumPy, SciPy, and Matplotlib.

Install dependencies with:

```bash
python -m pip install numpy scipy matplotlib
```

## Reproduce

Run:

```bash
python reproduce.py
```

The reference run reports RMSE values of approximately:

- Autonomous reconstruction: `0.199`
- Nonautonomous reconstruction: `0.350`
- Quadratic-drag reconstruction: `0.141`

The script also prints the method-comparison and sensitivity tables. Small numerical differences may occur across software versions.

## Scope

All data are synthetic. The script does not reproduce or claim experimental validation. The bucket/tank experiment discussed in the manuscript is intended to test only the autonomous transit-time inversion.

## Citation

Please cite the associated manuscript when reusing these materials. Add the final repository DOI or URL to the manuscript's Data and Code Availability section after this repository has been published.
