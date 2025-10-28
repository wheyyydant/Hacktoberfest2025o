a,b = map(int,input().split())
lcm = min(a,b)
n = lcm +1
while True:
    if n%a == 0 and n%b == 0:
        lcm = n
        break
    else:
        n +=1
print(lcm)
