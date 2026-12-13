num1 = int(input("Enter number 1: "))
num2 = int(input("Enter number 2: "))
num3 = int(input("Enter number 3: "))
num4 = int(input("Enter number 4: "))
num5 = int(input("Enter number 5: "))
num6 = int(input("Enter number 6: "))
num7 = int(input("Enter number 7: "))
num8 = int(input("Enter number 8: "))
numbers=[num1,num2,num3,num4,num5,num6,num7,num8] 
positive_Count=0
negative_Count=0
zeros=0
positive_sum=0
for num in numbers:
    if num>0:
        positive_Count+=1
        positive_sum+=num
    elif num<0:
        negative_Count+=1
    else:
        zeros+=1
print(positive_Count)
print(negative_Count)
print(zeros)
print(positive_sum)