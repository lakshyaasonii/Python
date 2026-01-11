class Person:
    def __init__(self,full_name,age ):
        self.name = full_name
        self.age = age
    def details(self):
        print("name: ", self.name,  " age: ", self.age)
        return

class Student(Person):
    def __init__(self,roll_number,full_name,age):
        self.rn = roll_number
        super().__init__(full_name,age)
    def information(self):
        print("name: ", self.name, " age: ", self.age, " roll_number: ", self.rn)
        return
    
p = Person("Lakshya Soni",20)
p.details()

s = Student("Shalini Soni",19)
s.details()

s2 = Student(117, "Rahul Yadav", 21)
s2.information()