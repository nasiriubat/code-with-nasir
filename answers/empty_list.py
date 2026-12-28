bill = float(input("Bill: "))
friends = []

if len(friends) == 0:
    print("Nobody to split the bill with")
else:
    each = bill / len(friends)
    for name in friends:
        print(name, "pays", each)
