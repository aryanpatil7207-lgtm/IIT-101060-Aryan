Numbers=(input("Enter the Number seperated by commas:"))
print(f"The Numbers entered are:{Numbers}")
Even=[]
Odd=[]
for num in Numbers.split(','):
    if int(num) %2 == 0:
        Even.append(int(num))
    else:
        Odd.append(int(num))
print(f"Even numbers:{Even}")
print(f"Even numbers:{Odd}")