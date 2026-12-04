n=int(input("enter the number of stairs: "))
if n<=2:
    print(n)

first=1
second=2

for i in range(3,n+1):
    current=first+second
    first=second
    second=current

print(second)
