class Car:
    # colour="black"
    @staticmethod
    def car_start():
        print("car is started")
    
    @staticmethod
    def car_stop():
        print("car is stop")
    
class Toyotacar(Car):
    def __init__(self,brand):
        self.brand=brand

Car1=Toyotacar("fortune")
Car2=Toyotacar("prius")

class Fortunure(Toyotacar):
    def __init__(self,type):
        self.type=type


Car1=Fortunure("diesel")
Car1.car_start()