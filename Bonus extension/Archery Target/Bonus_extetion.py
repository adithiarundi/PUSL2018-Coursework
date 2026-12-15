"""
Optional Bonus: Variance Reduction in Monte Carlo pi Estimation
Comparing Standard Uniform Sampling with Stratified and Quasi-Monte Carlo Methods

Setting (same as Task 1)
------------------------
Backboard : square  -1 <= x <= 1, -1 <= y <= 1   (area 4)
Target    : circle  x^2 + y^2 <= 1               (area pi)
P(hit)    = pi / 4   ->   pi_hat = 4 * (hits / N)

Three ways of choosing the N points inside the square:
  1. Standard MC   : N independent uniform points.
  2. Stratified    : square split into a k x k grid (N = k^2); one uniform
                     random point inside every cell.
  3. Quasi-MC      : scrambled Sobol low-discrepancy sequence (N = 2^m).

N is chosen from 4^5, 4^6, ..., 4^10 because these numbers are BOTH perfect
squares (needed by stratified) AND powers of two (needed by Sobol), so all
three methods can be compared at exactly the same N.

Every (method, N) experiment is repeated REPS times with different random
numbers so that the variance of the estimator can be measured.

"""

import os
import numpy as np
import pandas as pd
from scipy.stats import qmc
import matplotlib

matplotlib.use("Agg")  # draw to files, no window needed
import matplotlib.pyplot as plt

# --------------------------------------------------------------------------
# Settings
# --------------------------------------------------------------------------
MASTER_SEED = 2018          # fixed seed -> results are reproducible
REPS = 30                   # repetitions per (method, N)
M_VALUES = [10, 12, 14, 16, 18, 20]   # N = 2**m : 1024 ... 1,048,576
METHODS = ["Standard", "Stratified", "Sobol"]
OUT_DIR = os.path.dirname(os.path.abspath(__file__))


# --------------------------------------------------------------------------
# The three estimators
# --------------------------------------------------------------------------
def count_hits(x, y):
    """Number of points that land inside the circle of radius 1."""
    return int(np.count_nonzero(x * x + y * y <= 1.0))


def standard_pi(n, rng):
    """Standard Monte Carlo: n independent uniform points on [-1,1]^2."""
    x = rng.uniform(-1.0, 1.0, n)
    y = rng.uniform(-1.0, 1.0, n)
    return 4.0 * count_hits(x, y) / n


def stratified_points(n, rng):
    """One uniform random point in each cell of a k x k grid (n = k^2)."""
    k = int(round(np.sqrt(n)))
    if k * k != n:
        raise ValueError("Stratified sampling needs N to be a perfect square")
    i, j = np.meshgrid(np.arange(k), np.arange(k))
    u = rng.random((k, k, 2))                 # position inside each cell
    x = -1.0 + 2.0 * (i + u[..., 0]) / k      # map cell + offset to [-1, 1]
    y = -1.0 + 2.0 * (j + u[..., 1]) / k
    return x.ravel(), y.ravel()


def stratified_pi(n, rng):
    x, y = stratified_points(n, rng)
    return 4.0 * count_hits(x, y) / n


def sobol_points(m, rng):
    """2-D scrambled Sobol points, N = 2**m, mapped from [0,1)^2 to [-1,1)^2."""
    sampler = qmc.Sobol(d=2, scramble=True, seed=rng)
    p = sampler.random_base2(m)               # exactly 2**m points
    return 2.0 * p[:, 0] - 1.0, 2.0 * p[:, 1] - 1.0


def sobol_pi(m, rng):
    x, y = sobol_points(m, rng)
    n = 2 ** m
    return 4.0 * count_hits(x, y) / n


# --------------------------------------------------------------------------
# Run all experiments
# --------------------------------------------------------------------------
def run_experiments():
    seeds = np.random.SeedSequence(MASTER_SEED).spawn(
        len(METHODS) * len(M_VALUES) * REPS
    )
    s = iter(seeds)
    rows = []
    for method in METHODS:
        for m in M_VALUES:
            n = 2 ** m
            for rep in range(1, REPS + 1):
                rng = np.random.default_rng(next(s))
                if method == "Standard":
                    est = standard_pi(n, rng)
                elif method == "Stratified":
                    est = stratified_pi(n, rng)
                else:
                    est = sobol_pi(m, rng)
                rows.append((method, n, rep, est))
    return pd.DataFrame(rows, columns=["Method", "N", "Rep", "pi_hat"])


def summarise(df):
    """Mean, variance, bias, RMSE, mean |error| and variance-reduction factor."""
    out = []
    for (method, n), g in df.groupby(["Method", "N"], sort=False):
        est = g["pi_hat"].to_numpy()
        out.append(
            {
                "Method": method,
                "N": n,
                "Mean": est.mean(),
                "Variance": est.var(ddof=1),
                "StdDev": est.std(ddof=1),
                "Bias": est.mean() - np.pi,
                "RMSE": np.sqrt(np.mean((est - np.pi) ** 2)),
                "MeanAbsError": np.mean(np.abs(est - np.pi)),
            }
        )
    s = pd.DataFrame(out)
    base = s[s.Method == "Standard"].set_index("N")["Variance"]
    s["VRF"] = s.apply(lambda r: base[r.N] / r.Variance, axis=1)
    return s


def fitted_slopes(summary):
    """Slope of log(RMSE) versus log(N). Standard MC theory predicts -0.5."""
    res = {}
    for method, g in summary.groupby("Method", sort=False):
        res[method] = np.polyfit(np.log(g["N"]), np.log(g["RMSE"]), 1)[0]
    return res


# --------------------------------------------------------------------------
# Figures
# --------------------------------------------------------------------------
def figure_rmse(summary, slopes):
    colours = {"Standard": "#C0392B", "Stratified": "#2471A3", "Sobol": "#1E8449"}
    markers = {"Standard": "o", "Stratified": "s", "Sobol": "^"}
    fig, ax = plt.subplots(figsize=(7, 4.8), dpi=200)
    for method, g in summary.groupby("Method", sort=False):
        ax.loglog(
            g["N"], g["RMSE"], marker=markers[method], color=colours[method],
            lw=1.8, ms=6, label=f"{method} (slope {slopes[method]:.2f})",
        )
    n = np.array(sorted(summary["N"].unique()), dtype=float)
    ax.loglog(n, np.sqrt(np.pi * (4 - np.pi) / n), "k--", lw=1,
              label=r"Theory, standard MC: $\sqrt{\pi(4-\pi)/N}$")
    ax.set_xlabel("Number of points N")
    ax.set_ylabel(r"RMSE of $\hat{\pi}$ (30 repetitions)")
    ax.set_title(r"Error of the $\pi$ estimate versus sample size")
    ax.grid(True, which="both", alpha=0.3)
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "bonus_fig1_rmse_vs_N.png"))
    plt.close(fig)


def figure_points():
    n, m = 1024, 10
    rng = np.random.default_rng(MASTER_SEED)
    sets = {
        "Standard (random)": (rng.uniform(-1, 1, n), rng.uniform(-1, 1, n)),
        "Stratified (32 x 32 grid)": stratified_points(n, rng),
        "Sobol (scrambled)": sobol_points(m, rng),
    }
    t = np.linspace(0, 2 * np.pi, 400)
    fig, axes = plt.subplots(1, 3, figsize=(10.5, 3.7), dpi=200)
    for ax, (title, (x, y)) in zip(axes, sets.items()):
        inside = x * x + y * y <= 1
        ax.scatter(x[inside], y[inside], s=3, color="#1E8449")
        ax.scatter(x[~inside], y[~inside], s=3, color="#C0392B")
        ax.plot(np.cos(t), np.sin(t), "k", lw=0.8)
        ax.set_xlim(-1, 1)
        ax.set_ylim(-1, 1)
        ax.set_aspect("equal")
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_title(title, fontsize=10)
    fig.subplots_adjust(left=0.01, right=0.99, top=0.90, bottom=0.02, wspace=0.05)
    fig.savefig(os.path.join(OUT_DIR, "bonus_fig2_point_sets.png"))
    plt.close(fig)


# --------------------------------------------------------------------------
# Main
# --------------------------------------------------------------------------
if __name__ == "__main__":
    df = run_experiments()
    df.to_csv(os.path.join(OUT_DIR, "bonus_raw_results.csv"), index=False)

    summary = summarise(df)
    summary.to_csv(os.path.join(OUT_DIR, "bonus_summary.csv"), index=False)

    slopes = fitted_slopes(summary)
    figure_rmse(summary, slopes)
    figure_points()

    pd.set_option("display.width", 160)
    pd.set_option("display.float_format", lambda v: f"{v:.3e}" if abs(v) < 1e-3 else f"{v:.6f}")
    print(summary.to_string(index=False))
    print("\nFitted log-log slopes of RMSE vs N:")
    for k, v in slopes.items():
        print(f"  {k:<11s}{v:7.3f}")
