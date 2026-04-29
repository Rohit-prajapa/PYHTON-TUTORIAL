class Car:
    def __init__(self,type):
        self.type=type

    @staticmethod
    def start():
            print("car started")

    @staticmethod
    def stop():
            print("car stop")

class toyotaCar(Car):
    def __init__(self,name,type):
        super().__init__(type)
        self.name=name
        super().start()

car1=toyotaCar("preus","electric ")
print(car1.type)

