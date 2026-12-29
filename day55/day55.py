def check_tyre(r):
    if r == None:
        return "Missing"

    r = int(r)

    if r < 0 or r > 60:
        return "Invalid"
    elif r < 30:
        return "Low"
    elif r > 45:
        return "High"
    else:
        return "OK"


readings = ["28", "35", "50", None, "70", "45"]

warnings = 0

for r in readings:
    label = check_tyre(r)
    print(label)

    if label != "OK":
        warnings = warnings + 1

print("Warnings:", warnings)