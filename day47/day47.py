def check_reading(distance):
    if distance is None:
        message = "Sensor error"

    elif distance <= 5:
        message = "Brake"
        return message, 1

    elif distance <= 15:
        message = "Slow down"

    else:
        message = "Safe"

    return message, 0


brake_count=0
readings=[12, None, 5, 20]
for distance in readings:
    message,brake=check_reading(distance)
    brake_count=brake_count + brake
    print(message)

print("Final brake_count:", brake_count)