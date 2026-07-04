def login(fun):
    def inner():
        un=input("username: ")
        ps=input("password: ")
        if un=="Teja" and ps=="Sandeep":
            return fun()
        else:
            return "Invalid credentials"
    return inner

@login
def secure_file():
    return "securefile"
print(secure_file())