# ZeroDivisionError	Dividing by zero	10 / 0
# ValueError	Value is unsuitable for an operation	int("hello")
# TypeError	Incompatible types used together	"10" + 10
# IndexError	Accessing a list index that doesn't exist	[10, 20][5]
# NameError	Using an undefined variable name	print(total) when total was never defined
# KeyError	Accessing a missing dictionary key	{"name": "A"}["age"]


try:
    a=10
    b=0
    print("result",10/3)
except :
    print("write appropriate diviser")

else:
    print("visit again")

finally:
    print("thank you for visiting")
