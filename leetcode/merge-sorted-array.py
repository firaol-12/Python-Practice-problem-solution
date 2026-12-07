a1 = list(map(int, input().split()))
a2 = list(map(int, input().split()))
m=int(input())
n=int(input())

sa=a1[0:m]
nw=sa+a2
nw.sort()
a1[:]=nw
print(a1)