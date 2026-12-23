values = ["20", "5", None, "-4", "10"]

for value in values:
    if value is None:
        print("No value")
    else:
        number = int(value)

        if number < 0:
            print("Bad")
        elif number >= 10:
            print("Big")
        else:
            print("Small")

#TASK 2

numbers = [12, 7, 30, 10, 3]

count = 0
total = 0

for n in numbers:
    if n >= 10:
        count = count + 1
        total = total + n

print(count)
print(total)

#TASK 3

readings = [None, 0, 50, 49, -3]

for reading in readings:
    if reading is None:
        print("MISIING")
    elif reading < 0:
        print("INVALID")
    elif reading >= 50:
        print("HIGH")
    else:
        print("LOW")