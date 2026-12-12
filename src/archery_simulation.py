#Main Archery Monte Carlo Simulation to get the hits and misses

import math
import random
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

script_dir = os.path.dirname(os.path.abspath(__file__))
plots_dir = os.path.join(script_dir, "..", "results", "plots")
os.makedirs(plots_dir, exist_ok = True)

def simulation(n):
    hit_count = 0
    for i in range(n):
        x = random.uniform(-1,1) #As it is given as -1 < x < 1
        y = random.uniform(-1,1) #As it is given as -1 < y < 1
        d = math.sqrt(x**2 + y**2) #"d" is the distance between the center (0,0) and the landing point of the arrow
        if d <= 1: #To check whether the arrow hits inside the circle with the radius = 1
            hit_count += 1
    return hit_count

#Plot 1 to illustrate hits and misses
def scatter_plot(n = 3000):
    hit_x = []
    hit_y = []
    miss_x = []
    miss_y = []
    for i in range(n):
        x = random.uniform(-1,1)
        y = random.uniform(-1,1)
        if math.sqrt(x**2 + y**2) <= 1:
            hit_x.append(x)
            hit_y.append(y)
        else:
            miss_x.append(x)
            miss_y.append(y)

    est_pi = 4 * len(hit_x) / n
    fig, ax = plt.subplots(figsize = (6,6))
    ax.scatter(hit_x, hit_y, s = 4, color = "tab:green", label = f"Hit ({len(hit_x)})")
    ax.scatter(miss_x, miss_y, s = 4, color = "tab:red", label = f"Miss ({len(miss_x)})")
    ax.add_patch(plt.Circle((0,0), 1, fill = False, color = "black", linewidth = 1.5))
    ax.set_xlim(-1,1)
    ax.set_ylim(-1,1)
    ax.set_aspect("equal")
    ax.set_title(f"Archery target simulation (N = {n}, estimated Pi = {est_pi:.4f})")
    ax.set_xlabel("x (m)")
    ax.set_ylabel("y (m)")
    ax.legend(loc = "upper right", fontsize = 9)
    fig.tight_layout()
    fig.savefig(os.path.join(plots_dir, "archery_scatter.png"), dpi = 150)
    plt.close(fig)

#Plot 2 for the estimation of Pi
def convergence_plot():
    fig, ax = plt.subplots(figsize = (7, 4.5))
    ax.plot(trials, pi_estimates, "o-", color = "tab:blue", label = "Estimated Pi")
    ax.axhline(math.pi, color = "tab:red", linestyle = "--", label = f"Exact Pi = {math.pi:.5f}")
    for n, p in zip(trials, pi_estimates):
        ax.annotate(f"{p:.4f}", (n,p), textcoords = "offset points", xytext = (0, 8), ha = "center", fontsize = 9)
    ax.set_xscale("log")
    ax.set_xlabel("Number of trials N (log scale)")
    ax.set_ylabel("Estimated value of Pi")
    ax.set_title("Monte Carlo estimate of Pi converging with N")
    ax.grid(True, alpha = 0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(os.path.join(plots_dir, "pi_convergence.png"), dpi = 150)
    plt.close(fig)

exact_probability = math.pi / 4 #Calculates the probability of a hit where P(hits) = Area of the circle / Area of the square = pi / 4
print("The theoretical probability of a hit (pi/4): ",exact_probability)
print()

trials = [1000, 10000, 100000, 1000000]
pi_estimates = []

for n in trials:
    hits = simulation(n)
    misses = n - hits
    probability = hits / n
    pi = 4 * probability
    pi_estimates.append(pi)

    print("Number of total arrows: ", n)
    print("Total number of successful hits: ", hits)
    print("Total number of missed arrows: ", misses)
    print("Probability of a hit (estimation): ",probability)
    print("The pi value: ",pi)
    print("Error compared to real pi value: ", abs(pi - math.pi))
    print()

scatter_plot()
convergence_plot()
print("Saved as: archery_scatter.png and pi_convergence.png")

