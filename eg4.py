def fun():
    x=30
    def fun2():
        print(x)

    return fun2
k=fun()
print(k)
print(k.__closure__)