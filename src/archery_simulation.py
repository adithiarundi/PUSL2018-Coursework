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