#GCD

def find_gcd(a, b):
    while b > 0:
        a, b = b, a % b
    return a
print("GCD of 48 and 18:", find_gcd(48, 18))  

#divisors of the number 
def divisors(num):
    divs=[]
    for i in range(1,num+1):
        if num%i==0:
            divs.append(i)
    return divs
print(divisors(10))

#palindrome porgram 
def is_palindrome_loop(text):
    cleaned = str(text).lower().replace(" ", "")
    left = 0
    right = len(cleaned) - 1
    while left < right:
        if cleaned[left] != cleaned[right]:
            return False
        left += 1
        right -= 1
    return True
print(is_palindrome_loop("level"))   # True
print(is_palindrome_loop("python")) 
