class Car:
    @staticmethod
    def start():
        print("started car")
    
    @staticmethod
    def stop():
        print("stoped the car")


class toyotaCar(Car):
    def __init__(self,brand):
        self.brand=brand

class Fortuner(toyotaCar):
    def __init__(self,type):
        self.type=type

car1= Fortuner("diesel")
car1.start()
