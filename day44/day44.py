distances=[25, 12, 10, 8, 15, 10, 30]
danger_count=0
for distance in distances:
    if distance <=10:
        danger_count+=1

print(danger_count)