class Person:
    def __init__(self,full_name,age):
        self.name = full_name
        self.age = age
    def details(self):
        print("The name of the person is " , self.name , " and age is " , self.age)

#main calling
p1 = Person("Lakshya Soni",20)
p1.details()

p2 = Person("Rahul Yadav" ,21)
p2.details()
