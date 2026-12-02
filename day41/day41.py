def final_bill(bill):
    if bill >= 5000:
        discount=bill*20/100
    elif bill >= 2000:
        discount=bill*10/100
    else:
        discount=0

    return bill-discount

print(final_bill(6000))
print(final_bill(3000))
print(final_bill(1500))
print(final_bill(5000))
print(final_bill(2000))