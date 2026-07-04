def dec(x):
    def inner():
        print("HI")
        x()
        print("Bye")
        x()
    return inner
@dec
def fun():
    print("sandeep")
fun()