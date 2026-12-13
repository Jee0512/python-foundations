# find the divisors of the number
def divisors(n):
    for i in range(1, 1+n):
        if n%i==0:
            print(i) 
print(divisors(12))

#prime numbers
def is_prime(n):
    if n<1 :
        return False
    for i in range(2,n):
        if n%i:
            return False
        return True
print(is_prime(8))

#perfect number 
def is_perfect(n):
    if n<=1:
        return False
    total=0
    for i in range(1,n):
        if n%i==0:
            total+=i
    return total==n
print(is_perfect(28))
