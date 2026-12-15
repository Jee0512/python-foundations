
# reverse the number program
def reverse_num(num):
    reverse=0
    while num>0:
        digit=num%10
        reverse=reverse*10+digit 
        num=num//10
    return reverse
print(reverse_num(1234)) 

# power of the number 
def power_num(a,b):
    result=1
    for _ in range(b):
        result=result*a 
    return result
print(power_num(2,3))
