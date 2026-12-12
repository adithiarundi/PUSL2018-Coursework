
import random

# Task 2 simulation (500 trials)

TRIALS = 500
DAYS = 365

# Simulate 23 people
group_size = 23
shared_count = 0

for _ in range(TRIALS):
    birthdays = [random.randint(1, DAYS) for _ in range(group_size)]

    if len(birthdays) != len(set(birthdays)):
        shared_count += 1

estimated_probability = shared_count / TRIALS

print("Simulation for 23 people")
print("Number of trials:", TRIALS)
print("Groups with shared birthdays:", shared_count)
print("Estimated probability:", estimated_probability)


# Find the smallest group size with probability above 0.5
def exact_probability(n):
    no_match = 1

    for i in range(n):
        no_match *= (DAYS - i) / DAYS

    return 1 - no_match


n = 1

while exact_probability(n) <= 0.5:
    n += 1

print("\nSmallest group size:", n)
print("Exact probability:", exact_probability(n))


# Confirm using simulation
shared_count = 0

for _ in range(TRIALS):
    birthdays = [random.randint(1, DAYS) for _ in range(n)]

    if len(birthdays) != len(set(birthdays)):
        shared_count += 1

print("Confirmation simulation")
print("Groups with shared birthdays:", shared_count)
print("Estimated probability:", shared_count / TRIALS)

