distances = [150, None, 45, 10, 9, -5, "100"]

for distance in distances:
    if distance is None:
        print("Sensor error")
    else:
        distance = int(distance)

        if distance < 0:
            print("Unreal reading")
        elif distance >= 100:
            print("You are in clear")
        elif distance >= 10:
            print("Slow down")
        else:
            print("Brake!")