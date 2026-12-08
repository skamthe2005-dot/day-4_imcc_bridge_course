from total_rent import total_rent

class vehicle:
    def __init__(self,v_id,v_name,v_type,rental_price_per_day,days):
        self.v_id=v_id
        self.v_name=v_name
        self.v_type=v_type
        self.__rental_price_per_day=rental_price_per_day
        self.days=days

    def display(self):
        print("vehicle id=",self.v_id)
        print("vehicle name=",self.v_name)
        print("vehicle type=",self.v_type)
        print("per day rent=",self.price_per_day())

    def price_per_day(self):
        return self.__rental_price_per_day

    def setter(self,price):
        per_day_price=price
        per_day_price=self.__rental_price_per_day
        return per_day_price

    def total_rent(self,days):
        return total_rent(self.__rental_price_per_day,days) 

    def total_price(self):
        
        # price_total=self.days*self.__rental_price_per_day
        # try:
        #     price_total>=5000:
        #     print(" total price",price_total-(5/100)*price_total)
        #     return
        # except:
        #     print("some error occured ")
        
v1=vehicle(1,"fortuner","2",500,20)
print(v1.total_price())
v1.setter(1000)
v1.display()
