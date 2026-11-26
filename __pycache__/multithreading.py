from threading import Thread
from time import sleep

# def fun():
#     print("hello")

# t=Thread(target=fun)

# t.start()

# t.join()

# print("process ended")

# def fun():
#     for i in range(5):
#         print(i)
#         sleep(1)

# t=Thread(target=fun)

# t.start()
# t.join()

# print("program ended")

# def fun():
#     for i in range(5):
#         print(i)
#         sleep(1)

# t=Thread(target=fun)

# t.start()

# def fun1():
#     for i in range(5):
#         print(i,end=" ")
#         sleep(1)

# def fun2():
#     for i in range(3,9):
#         print(i,end=" ")
#         sleep(1)

# t1=Thread(target=fun1)
# t2=Thread(target=fun2)

# t1.start()
# t2.start()

# t1.join()
# t2.join()

# print("ended")

# def square(num):
#     print(f"square : {num *  num}")

# def cube(num):
#     print(f"cube : {num*num*num}")

# t1=Thread(target=square , args=(4,))
# t2=Thread(target=cube , args=(4,))

# t1.start()
# t2.start()

# t1.join()
# t2.join()

# print("ended")

def product_search():
    print("searching product")
    sleep(2)
    print("product found successfully")

def add_to_cart():
    print("adding product to cart")
    sleep(3)
    print("product added to cart successfully")

def payment():
    print("payment processing")
    sleep(4)
    print("payment completed successfully")

print("online shoping started \n")

t1=Thread(target=product_search)
t2=Thread(target=add_to_cart)
t3=Thread(target=payment)

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()

print("order placed successfully")
print("thank you")




