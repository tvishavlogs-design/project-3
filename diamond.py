rows = int(input("enter the number of rows: "))
half = (rows + 1) // 2

for i in list(range(1, half + 1)) + list(range(half - 1, 0, -1)):
    spaces = " " * (half - i)
    numbers = "".join(str(n) for n in range(1, 2 * i))
    print(spaces + numbers)