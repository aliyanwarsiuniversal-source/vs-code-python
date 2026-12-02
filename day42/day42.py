marks = []

if len(marks) == 0:
    print("No marks today")
else:
    best = marks[0]

    for m in marks:
        if m > best:
            best = m

    print(best)

#variation
marks = [50]

if len(marks) == 0:
    print("No marks today")
else:
    best = marks[0]

    for m in marks:
        if m > best:
            best = m

    print(best)


