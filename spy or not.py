n=int(input())
s=0
p=1
while n!=0:
    d=n%10
    s=s+1
    p=p*1
    n=n//10
if s==p:
    print("spy number")
else:
    print("not spy number")
