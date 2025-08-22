def simple(func):
    def wrapper():
        print('before the functions runs')
        func()
        print('afer the functions runs')
    return wrapper    




def user():
    print('hello')
    print('hello')

myuser = simple(user)  # <-- this is where `func` comes from
print(myuser)