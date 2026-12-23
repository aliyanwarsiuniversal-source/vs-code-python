def battery_label(reading):
    if reading is None:
        return "Missing"

    n = int(reading)

    if n < 20:
        return "Low"
    elif n > 80:
        return "Full"
    else:
        return "OK"


readings = ["15", None, "20", "80", "81", "50"]
warnings = 0

for reading in readings:
    label = battery_label(reading)
    print(label)

    if label == "Low" or label == "Missing":
        warnings += 1

print("Warnings:", warnings)