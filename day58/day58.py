temps=[72,85,64,91,78,88]
hot_count=0
hottest=temps[0]
coolest=temps[0]

for temp in temps:
    if temp > 80:
        hot_count= hot_count + 1

    if temp > hottest:
        hottest=temp

    if temp < coolest:
        coolest = temp


print("Hot GPUs:",hot_count)
print("Hottest:",hottest)
print("Coolest:",coolest)