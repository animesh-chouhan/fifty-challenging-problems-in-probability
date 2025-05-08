# 50 Challenging Problems in Probability
# 14. Collecting Coupons
# Coupons in cereal boxes are numbered 1 to 5, and a set of one of each is required for a prize.
# With one coupon per box, how many boxes on the average are required to make a complete set?

import random


# Simulation parameters
T = 100000  # Number of trials
random.seed(69)  # Seed for reproducibility

coupons = [1, 2, 3, 4, 5]
win = [7, 11]
loss = [2, 3, 12]


def simulate():
    b = 0
    coupon_set = set()
    while len(coupon_set) != 5:
        coupon_set.add(random.choice(coupons))
        b += 1
    return b


# Simulate
B = 0
for _ in range(T):
    B += simulate()

# Win Percentage
print("Expected number of boxes:", B / T)
