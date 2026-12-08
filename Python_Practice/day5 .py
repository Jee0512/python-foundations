# find the divisors of the number
def divisors(n):
    for i in range(1, 1+n):
        if n%i==0:
            print(i) 
print(divisors(12))
