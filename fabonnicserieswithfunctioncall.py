def fibo(n):
    a=0;
    b=1;
    for i in range(n+1):
        temp=a;
        a=b;
        b=temp+b;
    return a;
for c in range(0,13):
    print(fibo(c));
