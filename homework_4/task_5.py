import math
import random

def random01():
    while True:
        x = random.random()
        if 0 < x < 1:
            return x

def estimate_pi(n):
    counter = 0

    for _ in range(n):
        a = random01()
        b = random01()

        if math.sqrt(a ** 2 + b ** 2) <= 1:
            counter += 1

    print(4 * counter / n)

if __name__ == "__main__":
    for n in [10, 1000, 100000, 10000000]:
        estimate_pi(n)