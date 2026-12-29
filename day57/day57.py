charges = [85, 15, 40, 9, 60]
print("Cars:",len(charges))

print("First:",charges[0])

print("Last:",charges[len(charges)-1])

low_count=0

for charge in charges:
    if charge <20:
        low_count=low_count+1

print("Low Cras:",low_count)

charges.append(30)

print("Cars now:",len(charges))