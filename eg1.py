
def fun(a,b):
    def fun2():
        print("Hello")
        print(a,b)
    return fun2
k=fun(10,20)
k.__closure__[0].cell_contents=1
k()
print(k.__closure__[0].cell_contents)
print(k.__closure__[1].cell_contents)




