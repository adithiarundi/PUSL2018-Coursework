#Main Archery Monte Carlo Simulation to get the hits and misses
import math
import random
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def simulation(n):
    hit_count = 0
    for i in range(n):
        x = random.uniform(-1,1) #As it is given as -1 < x < 1
        y = random.uniform(-1,1) #As it is given as -1 < y < 1
        d = math.sqrt(x**2 + y**2) #"d" is the distance between the center (0,0) and the landing point of the arrow
        if d <= 1: #To check whether the arrow hits inside the circle with the radius = 1
            hit_count += 1
    return hit_count

#simulation for smallar bullseye target with radius = 0.5
def simulation_small_bullseye(n):
    hit_count = 0

    for i in range(n):
        x = random.uniform(-1,1) #As it is given as -1 < x < 1
        y = random.uniform(-1,1) #As it is given as -1 < y < 1
        d = math.sqrt(x**2 + y**2) #"d" is the distance between the center (0,0) and the landing point of the arrow
        if d <= 0.5: #To check whether the arrow hits inside the circle with the radius = 0.5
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
    fig.savefig("results/plots/archery_scatter.png", dpi = 150)
    plt.close(fig)

#Plot 2 to illustrate hits and misses r = 0.5
def small_bullseye_scatter_plot(n=3000):
    hits_x = []
    hits_y = []
    misses_x = []
    misses_y = []

    for i in range(n):
        x = random.uniform(-1, 1)
        y = random.uniform(-1, 1)

        d = math.sqrt(x**2 + y**2)

        if d <= 0.5:
            hits_x.append(x)
            hits_y.append(y)
        else:
            misses_x.append(x)
            misses_y.append(y)

    plt.figure(figsize=(7, 7))

    plt.scatter(misses_x, misses_y, color="lightcoral",
                s=5, label="Misses")

    plt.scatter(hits_x, hits_y, color="blue",
                s=5, label="Hits")

    circle = plt.Circle((0, 0), 0.5, fill=False,
                        color="black", linewidth=2)

    plt.gca().add_patch(circle)

    plt.xlim(-1, 1)
    plt.ylim(-1, 1)
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.title("Monte Carlo Archery Simulation (r = 0.5)")
    plt.legend()
    plt.grid(True)

    plt.savefig("results/plots/small_bullseye_scatter.png",
                dpi=300, bbox_inches="tight")

    plt.close()

    print("Small bullseye scatter plot saved!")


#Plot 3 for the estimation of Pi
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
    fig.savefig("results/plots/pi_convergence.png", dpi = 150)
    plt.close(fig)

exact_probability = math.pi / 4 #Calculates the probability of a hit where P(hits) = Area of the circle / Area of the square = pi / 4
print("The theoretical probability of a hit (pi/4): ",exact_probability)
print()

# 10 repitions of the simulation for each value of N
def repeat_experiments(n, repetitions=10):
    all_results = {}

    for n in trials:
        results = []

        print("\n====================================")
        print(f"RESULTS FOR N = {n}")
        print("====================================")

        for experiment in range(repetitions):
        
            hits = simulation(n)
            misses = n - hits
            probability = hits / n
            pi_estimate = 4 * probability
            results.append((pi_estimate))

            print(f"Experiment {experiment + 1}:")
            print(f"Hits: {hits}")
            print(f"Misses: {misses}")
            print(f"Probability: {probability:.4f}")
            print(f"Pi Estimate: {pi_estimate:.6f}")
            print()

        all_results[n] = results

    return all_results

trials = [1000, 10000, 100000, 1000000]
repeated_results = repeat_experiments(trials, repetitions=10)

pi_estimates = []
for n in trials:

    print(f"\nRunning simulation for N = {n}")

    hits = simulation(n)
    misses = n - hits

    probability = hits / n
    pi_estimate = 4 * probability

    pi_estimates.append(pi_estimate)

    print("Total arrows:", n)
    print("Hits:", hits)
    print("Misses:", misses)
    print("Estimated probability:", probability)
    print("Estimated Pi:", pi_estimate)
    print("Error:", abs(pi_estimate - math.pi))

small_probability = math.pi / 16 #Calculates the probability of a hit where P(hits) = Area of the small circle / Area of the square = pi / 16
print("\n=============================================================================")
print("SMALLER BULLSEYE SIMULATION")
print("=============================================================================")
print("\nBullseye radius = 0.5")
print("Theoretical probability for small bullseye (pi/16):", small_probability)

small_trials = [1000, 10000, 100000, 1000000]
for n in small_trials:
    hits = simulation_small_bullseye(n)
    misses = n - hits
    probability = hits / n
    pi_estimate = 16 * probability

    pi_estimate = 16 * probability
    calculation_error = abs(pi_estimate - math.pi)

    print("\nNumber of arrows:", n)
    print("Successful hits:", hits)
    print("Missed arrows:", misses)
    print("Estimated hit probability:", probability)
    print("Estimated Pi:", pi_estimate)
    print("Error compared to actual Pi:", calculation_error)

#calculation_error = abs(pi_estimate - math.pi)
#calculates the absolute difference between your estimated π and the actual π.
#       eg : 2.928 - 3.14159 = 0.21359
#            That's the numerical error you want to display.   

scatter_plot()
convergence_plot()
small_bullseye_scatter_plot()
