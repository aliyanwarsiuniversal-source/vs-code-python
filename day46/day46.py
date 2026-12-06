marks = [39, 40, 75, 0, 40, 88]
marks_count=0
for mark in marks:
    if mark >=40:
        marks_count+=1

print(marks_count)

#TASK 2

prices=[100,250,500,501,99,1000,500]
cheap_count=0
medium_count=0
expensive_count=0

for price in prices:
    if price <=100:
        cheap_count+=1
    elif price <=500:
        medium_count+=1
    else:
        expensive_count+=1

print(cheap_count)
print(medium_count)
print(expensive_count)