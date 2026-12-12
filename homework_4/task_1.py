import math

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

if __name__ == "__main__":
    for x in [1, 2, 3, 4, 17, 20, 29, 100]:
        print(x, is_prime(x))