class Car:
    def __inti__(self):
        self.acc=False
        self.brk=False
        self.clutch=False
    
    def start(self):
        self.acc=True
        self.clutch=True
        print("car is started")

car1=Car()
car1.start()