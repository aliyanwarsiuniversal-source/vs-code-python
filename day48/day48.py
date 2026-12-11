speed = float(input("Enter speed: "))

if speed < 0:
    print("sensor error")

elif speed >=80:
    print("warning")

else:
    print("no warning")