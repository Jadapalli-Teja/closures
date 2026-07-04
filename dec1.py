def dec(x):
    def inner(n):
        print("starting this function")
        x(n)
        print("ending this function")
    return inner

@dec#greet=dec(greet)
def greet(name):
    print(f"Hello {name}")
print(greet.__name__)
greet('sandeep')