def fun():
    count=0
    def fun2():
        nonlocal count
        count+=1
        print(count)
    return fun2
x=fun()
print(x.__name__)
x()
x()
x()
x()
k=fun()
k()