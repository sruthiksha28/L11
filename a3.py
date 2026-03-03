num = int(input("ENTER A NUMBER TO FIND OUT WEATHER ITS A ARMSTRONG NUM: "))
sum = 0
temp = num
while temp>0:
    digit = temp%10
    sum =sum + (digit**3)
    temp=temp//10

if num == sum:
    print(num,"is an armstrong num")
else:
    print(num,"is not an armstrong num")