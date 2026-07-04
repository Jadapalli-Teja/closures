def fun():
    def fun2():
        print("Hello")
    return fun2()
x=fun()
print(x)