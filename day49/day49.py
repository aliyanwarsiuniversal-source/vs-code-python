minutes = int(input("Enter charging time in minutes: "))

if minutes <0:
    print("Invalid time")

else:
    hours=minutes //60
    leftover=minutes %60

    print(hours,"hours",leftover,"minutes")