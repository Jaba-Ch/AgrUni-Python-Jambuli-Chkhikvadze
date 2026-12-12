from task_2 import gcd

def print_lcm(a, b):
    result = a * b // gcd(a, b)
    print(f"LCM of {a} and {b} is {result}.")

if __name__ == "__main__":
    print_lcm(1000, 400)
    print_lcm(500, 50)
    print_lcm(7, 13)