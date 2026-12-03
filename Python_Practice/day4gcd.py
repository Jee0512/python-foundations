#GCD

def find_gcd(a, b):
    while b > 0:
        a, b = b, a % b
    return a
print("GCD of 48 and 18:", find_gcd(48, 18))  
