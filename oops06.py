#multilevel inheritance

class GrandParent:
    def __init__(self,grandparent_name):
        self.gn = grandparent_name
    def M1(self):
        print("grandparent name: ", self.gn)

class Parent (GrandParent):
    def __init__(self,parent_name,grandparent_name):
        super().__init__(grandparent_name)
        self.pn = parent_name
    def M2(self):
        super().M1()
        print("Parent name: ",self.pn)

class Child(Parent):
    def __init__(self,grandparent_name,parent_name,child_name):
        super().__init__(parent_name,grandparent_name)
        self.cn = child_name
    def M3(self):
        super().M2()
        print("Child name: ", self.cn)
    
c = Child("Niranjan Prasad Soni","Yogesh kumar Soni","Lakshya Soni")
c.M3()
c.M2()
c.M1()


        
