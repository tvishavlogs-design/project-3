rows=int(input("please enter the number of rows u want"))
number=1
print("floyd triangle")
for i in range(1, rows + 1):
    for j in range(1, i + 1):
        print(number, end=" ")
        number=number + 1
    print()
    
