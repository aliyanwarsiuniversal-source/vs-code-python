temps = [72, 85, 64, 91, 78]

best = 0

for index in range(1, len(temps)):
    if temps[index] > temps[best]:
        best = index

print("Hottest GPU index:", best)
print("Temperature:", temps[best])