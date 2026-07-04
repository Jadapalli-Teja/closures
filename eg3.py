def multiplier(x):
    def inner(a):
        return a*x
    return inner
x=multiplier(3)
y=multiplier(5)
print(x(20))
print(y(25))