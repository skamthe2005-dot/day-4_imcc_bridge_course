def fun(func):
    def inner(*args):
        print("function started")
        result=func(*args)
        print(result)
        print("function ended")
    return inner

@fun
def fun2(*num):
    sum=0
    for i in num:
        sum+=i
    return sum

fun2(1,2,3)


def deco(func):
    def inner(*args):
        print("function started")
        result=func(*args)
        print(result)
        print("function ended")
    return inner

@deco
def fact(*num):
    factioral=1
    for i in num:
        if i==0:
            return 1
        else:
            factioral=(fact*fact(i-1))
    return factioral

fact(2,3)
