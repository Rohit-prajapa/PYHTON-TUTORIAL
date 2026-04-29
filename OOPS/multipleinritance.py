class Father:
    def Father__info(self):
        print("Father: harworking and responsible")
    
class Mother:
    def Mother_info(self):
        print("Mother: loving and caring")

class child(Father, Mother):
    def child__info(self):
        print("learn from both parent")

c=child()
c.Father__info()
c.Mother_info()
c.child__info()