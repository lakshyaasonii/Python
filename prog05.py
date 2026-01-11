while(True):
    name = input("Enter name of the person: ")
    age = int(input("Enter age of the person: "))
    voting = "Eligible" if age >= 18 else "Not eligible"
    
    if(voting == "Eligible"):
        print(name, " is eligible for voting because its age is ", age)
    elif(voting == "Not eligible"):
        print(name, " is not eligible for voting because its age is ", age)
    
    
