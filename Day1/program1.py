# find the last digit 
def get_last_digit(value):
  return value % 10
num = int(input("enter the number : "))
result = get_last_digit(num)
print(result)

#count digit in the number

def count_digit(num):
    count=0
    while num>0:
        num=num//10
        count+=1
    return count
print(count_digit(1234))
