def to_text(total):
    if total < 0:
        return "error"
    else:
        hours = total // 60
        minutes = total % 60
        return f"{hours} h {minutes} min"


print(to_text(0))
print(to_text(59))
print(to_text(60))
print(to_text(135))
print(to_text(-5))

