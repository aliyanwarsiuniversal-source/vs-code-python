#TASK 1
charges=[20,79,80,None,5]

for charge in charges:
    if charge ==None:
        print("No reading")
    elif charge <20:
        print("LOW")
    elif charge <80:
        print("OK")
    else:
        print("FULL")   


#TASK 2
count=0

for server in range(1,9):
    tempertaure=30+(server*5)

    if tempertaure >=55:
        count=count+1

print(count)


#TASK 3
price=40
for shares_text in ["25","8"]:
    shares= int(shares_text)
    cost= shares*price
    print("Cost:"+ str(cost))
