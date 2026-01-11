#basic class and objects

class Car:
    def details(self):
        print("Car is this...", self.name)

c1 = Car()
c1.name = "Bugatti"
c1.details()

c2 = Car()
c2.name = "BMW"
c2.details()
