def fib(n):
    if n<=1:
        return n
    a,b = 0,1
    series = []
    for _ in range(n):
        series.append(a)
        a,b = b, a+b
    
    return series

def fib_generator(n):
    a,b = 0,1
    for i in range(n):
        yield a
        a,b = b,a+b

print(list(fib_generator(5)))
print(fib(5))