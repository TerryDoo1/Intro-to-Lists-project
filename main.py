user = 5
list = []

while user != 0:
    user = float(input("enter number/s enter 0 to stop "))
    if (10*user) % 10 == 0:
        user = int(user)
    list.append(user)
    
list.pop()
list.sort()
print(list)
