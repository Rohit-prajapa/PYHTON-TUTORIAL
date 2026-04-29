class Car:
    colour="balck"
    @staticmethod
    def start():
        print("started car")
    
    @staticmethod
    def stop():
        print("stoped the car")


class toyotaCar(Car):
    def __init__(self,name):
        self.name=name

car1=toyotaCar("fortuner")
car2=toyotaCar("prius")
# print(car1.name)
# print(car2.name)
# print(car1.start())
# print(car1.stop())
print(car1.colour)