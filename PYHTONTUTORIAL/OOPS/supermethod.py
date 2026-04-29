class Car:
    def __init__(self,type):
        self.type=type
        
    @staticmethod
    def car_start():
        print("car is started")
    
    @staticmethod
    def car_stop():
        print("car is stop")
    
class Toyotacar(Car):
    def __init__(self,name,type):
        self.name=name
        super().__init__(type)
        super().car_start()

Car1=Toyotacar("prius","electric")
print(Car1.type)


