# Initial-Condition Response Theory

Reproducibility materials accompanying the research manuscript:

**Initial-Condition Response Theory for Separable Scalar Differential Equations: Transit-Time Inversion, Non-Identifiability, Stability, and Applications**

**Author:** Yusuf Hussaini Hussaini  
**Research status:** Independent research  
**Manuscript date:** 30 December 2026

## Overview

This repository contains Python code and figures for reproducing the manuscript's synthetic numerical examples on inverse reconstruction from transit-time data. The examples cover autonomous and nonautonomous separable scalar differential equations, together with a quadratic-drag application.

## Repository contents

- `reproduce.py` — regenerates the numerical examples and reports reconstruction errors and comparison tables.
- `figures/` — figures accompanying the numerical examples.
- `requirements.txt` — Python package requirements.
- `LICENSE` — MIT License.

## Requirements

Python 3 with NumPy, SciPy, and Matplotlib.

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

## Reproduce the results

From the repository root, run:

```bash
python reproduce.py
```

The reference run reports approximate root-mean-square errors (RMSE):

| Numerical example | RMSE |
|---|---:|
| Autonomous reconstruction | 0.199 |
| Nonautonomous reconstruction | 0.350 |
| Quadratic-drag reconstruction | 0.141 |

The script also prints the method-comparison and sensitivity tables. Small numerical differences may occur across software versions.

## Scope and limitations

All datasets used by the script are synthetic. These computations demonstrate the numerical examples and are not experimental validation.

The separate bucket/tank-draining experiment associated with the research programme is intended to test only the autonomous transit-time inversion. It is not represented as validation of the nonautonomous theory or of the full theoretical framework.

## Citation

If you use or adapt these materials, please cite the associated manuscript:

> Hussaini, Y. H. (2026). *Initial-Condition Response Theory for Separable Scalar Differential Equations: Transit-Time Inversion, Non-Identifiability, Stability, and Applications*. Independent research manuscript.

**Code repository:** https://github.com/hyleresco/initial-condition-response-theory

A versioned archival DOI will be added here after the repository is archived with Zenodo. Until then, cite the GitHub repository URL above.

## License

The code and accompanying materials in this repository are distributed under the MIT License. See [LICENSE](LICENSE).
