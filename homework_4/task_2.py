def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def print_gcd(a, b):
    print(f"GCD of {a} and {b} is {gcd(a, b)}.")

if __name__ == "__main__":
    print_gcd(1000, 400)
    print_gcd(10000, 17)
    print_gcd(48, 18)