#single level inheritance

class Person:
    def M1(self):
        print("Person")
        return
class Student(Person):
    def M2(self):
        print("Student")
        return

p1 = Person()
p1.M1()

s1 = Student()
s1.M2()
s1.M1()