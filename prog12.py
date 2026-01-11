# wap to print all elements of the list

list = [20, 40, 30, 60, 42, 66, 120]

#method 01
def M1(list):
    i = 0
    while i <= (len(list) - 1):
        print(list[i])
        i += 1

#method 02
def M2(list):
    for element in list:
        print(element)

#final aclling
while(True):
    n = int(input("Enter method: "))
    if n == 1:
        M1(list)
    else:
        M2(list)    
