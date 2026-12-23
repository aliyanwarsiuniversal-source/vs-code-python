distances = [150, 100, 45, 10, 9]

for distance in distances:
    if distance >= 100:
        print("Safe")
    elif distance >= 10:
        print("Slow down")
    else:
        print("Brake!")