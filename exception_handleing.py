# ZeroDivisionError	Dividing by zero	10 / 0
# ValueError	Value is unsuitable for an operation	int("hello")
# TypeError	Incompatible types used together	"10" + 10
# IndexError	Accessing a list index that doesn't exist	[10, 20][5]
# NameError	Using an undefined variable name	print(total) when total was never defined
# KeyError	Accessing a missing dictionary key	{"name": "A"}["age"]

marks=int(input("enter marks :"))
try:
    if marks >100 or marks <0:
        raise ValueError("enter valid marks")
except :
    print("write appropriate diviser")

else:
    print("visit again")

finally:
    print("thank you for visiting")
