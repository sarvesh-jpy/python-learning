from functools import wraps

def my_decode(func):
    @wraps(func)
    def wrapper():
        print("before function runs")
        func()
        print("after function runs")

    return wrapper



@my_decode
def shar():
    print("afsafssfff")
shar()

@my_decode
def greet():
    print("afasfasfs")
greet()

