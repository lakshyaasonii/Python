class Summation:
    def sum01(self,a,b):
        print(a+b)
        return
    def sum02(self,a,b,c):
        print(a+b+c)
        return

class Difference (Summation):
    def diff01(self,a,b):
        if(a>=b):
            print(a-b)
        else:
            print(-1*(a-b))

s = Summation()
s.sum01(2,3)

d = Difference()
d.diff01(12,10)
d.sum01(12,18)
