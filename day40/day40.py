#TASK 1
def ground_fee(sessions):
    if sessions > 10:
        return 0
    else:
        return 400

def total_fee(sessions):
    fee = ground_fee(sessions)
    total = (sessions * 200) + fee
    return total


print(total_fee(15))
print(total_fee(6))
print(total_fee(10))

#TASK 2
def goal_bonus(goals):
    if goals > 20:
        return 5000


print(goal_bonus(25))
print(goal_bonus(12))
print(goal_bonus(20))
print(goal_bonus(12) + 100)

#TASK 3
def count_above(prices, limit):
    count = 0

    for p in prices:
        if p > limit:
            count = count + 1

    return count


print(count_above([450, 1200, 900, 2000, 1500, 600], 1000))
print(count_above([450, 1200, 900, 2000, 1500, 600], 2000))
print(count_above([1000, 1000], 1000))
print(count_above([], 1000))

#TASK 4
def label(runs):
    if runs >= 100:
        return "century"
    elif runs >= 50:
        return "half-century"
    else:
        return "keep going"


print(label(100))
print(label(99))
print(label(50))
print(label(49))
print(label(0))

