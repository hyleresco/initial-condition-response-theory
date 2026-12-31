
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.interpolate import UnivariateSpline
from scipy.optimize import brentq
from scipy.signal import savgol_filter

KAPPA = 2.0
INTERIOR = slice(5, -5)

def rmse(a, b):
    return float(np.sqrt(np.mean((a[INTERIOR] - b[INTERIOR]) ** 2)))

def spline_derivative(x, y, sigma, kappa=KAPPA):
    spl = UnivariateSpline(x, y, k=3, s=len(x) * sigma**2 * kappa)
    return spl(x), spl.derivative()(x)

# Example 1: autonomous, g(y)=1+y^2
m1 = np.linspace(0.2, 4.5, 120)
g1 = 1 + m1**2
rng = np.random.default_rng(1)
sig1 = 0.002
T1 = np.pi/2 - np.arctan(m1) + sig1 * rng.standard_normal(m1.size)
_, dT1 = spline_derivative(m1, T1, sig1)
g1_hat = -1.0 / dT1
rmse_auto = rmse(g1_hat, g1)

# Example 2: nonautonomous, f(x)=1+x^2
rng = np.random.default_rng(2)
sig2 = 0.001
Ginv = lambda s: brentq(
    lambda x: x + x**3/3.0 - s, 0.0, 20.0
)
xA = np.array([
    Ginv(s) for s in np.pi/2 - np.arctan(m1)
])
xA_obs = xA + sig2 * rng.standard_normal(m1.size)
xs, dx = spline_derivative(m1, xA_obs, sig2)
g2_hat = -1.0 / ((1 + xs**2) * dx)
rmse_non = rmse(g2_hat, g1)

# Boundary-margin sensitivity for Example 2 (same fit, different evaluation window)
margins = [3, 5, 8, 10, 12, 15, 20]
margin_rmse = [
    float(np.sqrt(np.mean((g2_hat[k:-k] - g1[k:-k]) ** 2)))
    for k in margins
]
xA_prime = -1.0 / ((1 + xA**2) * (1 + m1**2))
H_prime = -1.0 / (1 + m1**2)  # H(m) = G(x_A(m))
c0_xA = float(np.min(np.abs(xA_prime)))
c0_H = float(np.min(np.abs(H_prime)))

# Example 3: quadratic drag
g0, c = 9.81, 0.5
a = np.sqrt(g0 / c)
A = 0.8 * a
m3 = np.linspace(0.05*a, 0.75*a, 100)
T3 = (1/np.sqrt(g0*c)) * (
    np.arctanh(A/a) - np.arctanh(m3/a)
)
R3 = g0 - c*m3**2
rng = np.random.default_rng(3)
sig3 = 0.002
T3_obs = T3 + sig3 * rng.standard_normal(m3.size)
_, dT3 = spline_derivative(m3, T3_obs, sig3)
R3_hat = -1.0 / dT3
rmse_drag = rmse(R3_hat, R3)

# Method comparison: 20 realizations per noise level
levels = [0.0002, 0.0005, 0.001, 0.002, 0.005, 0.01]
rows, curves = [], {"fd": [], "sg": [], "sp": []}
rng = np.random.default_rng(4)
h = m3[1] - m3[0]

for noise in levels:
    acc = {"fd": [], "sg": [], "sp": []}
    for _ in range(20):
        Tn = T3 + noise * rng.standard_normal(m3.size)
        acc["fd"].append(
            rmse(-1.0/np.gradient(Tn, m3), R3)
        )
        acc["sg"].append(
            rmse(
                -1.0/savgol_filter(
                    Tn, 15, 3, deriv=1, delta=h
                ), R3
            )
        )
        _, derivative = spline_derivative(m3, Tn, noise)
        acc["sp"].append(rmse(-1.0/derivative, R3))

    row = [float(np.mean(acc[k])) for k in ("fd", "sg", "sp")]
    rows.append((noise, *row))
    for key, value in zip(("fd", "sg", "sp"), row):
        curves[key].append(value)

# Smoothing-parameter sensitivity
kappas = [0.25, 0.5, 1.0, 2.0, 5.0, 10.0, 50.0]
sens = []
for kp in kappas:
    _, d1 = spline_derivative(m1, T1, sig1, kp)
    xs_k, d2 = spline_derivative(m1, xA_obs, sig2, kp)
    sens.append((
        kp,
        rmse(-1.0/d1, g1),
        rmse(-1.0/((1 + xs_k**2)*d2), g1)
    ))

# Figure 1: autonomous and nonautonomous reconstruction
fig, ax = plt.subplots(1, 2, figsize=(10, 4))
ax[0].plot(m1, g1, "k-", lw=2, label="true")
ax[0].plot(
    m1[INTERIOR], g1_hat[INTERIOR], "o", ms=3,
    label="reconstructed"
)
ax[0].set_title("Autonomous inversion")
ax[0].set_xlabel("initial value m")
ax[1].plot(m1, g1, "k-", lw=2, label="true")
ax[1].plot(
    m1[INTERIOR], g2_hat[INTERIOR], "o", ms=3,
    label="reconstructed"
)
ax[1].set_title("Nonautonomous inversion")
ax[1].set_xlabel("initial value m")
for axis in ax:
    axis.legend()
    axis.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("inversion_results.png", dpi=200)
plt.close()

# Figure 2: drag-law reconstruction
fig, ax = plt.subplots(figsize=(6.2, 4))
ax.plot(m3, R3, "k-", lw=2, label="true law")
ax.plot(
    m3[INTERIOR], R3_hat[INTERIOR], "o", ms=3,
    label="reconstructed"
)
ax.set_xlabel("initial speed m (m/s)")
ax.set_ylabel("net acceleration (m/s^2)")
ax.legend()
ax.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("drag_law_reconstruction.png", dpi=200)
plt.close()

# Figure 3: method comparison
fig, ax = plt.subplots(figsize=(6.2, 4))
for key, label, marker in (
    ("fd", "Finite difference", "s"),
    ("sg", "Savitzky-Golay", "^"),
    ("sp", "Smoothing spline", "o")
):
    ax.loglog(levels, curves[key], marker=marker, label=label)
ax.set_xlabel("noise standard deviation")
ax.set_ylabel("interior RMSE")
ax.legend()
ax.grid(alpha=0.3, which="both")
plt.tight_layout()
plt.savefig("method_comparison.png", dpi=200)
plt.close()

print(f"autonomous RMSE    {rmse_auto:.3f}")
print(f"nonautonomous RMSE {rmse_non:.3f}")
print(f"drag RMSE          {rmse_drag:.3f}")
print("sigma, finite-diff, savgol, spline")
for row in rows:
    print(f"{row[0]:<8} {row[1]:.3f} {row[2]:.3f} {row[3]:.3f}")
print("kappa, autonomous RMSE, nonautonomous RMSE")
for row in sens:
    print(f"{row[0]:<6} {row[1]:.3f} {row[2]:.3f}")
print("margin, nonautonomous RMSE")
for k, value in zip(margins, margin_rmse):
    print(f"{k:<6} {value:.3f}")
print(f"min |x_A'| on grid {c0_xA:.6f}")
print(f"min |H'| on grid {c0_H:.6f}")
