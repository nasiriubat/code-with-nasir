bill = float(input("Bill: "))
friends = ["Milan", "Omar", "Leo", "Sam"]

each = bill / len(friends)
for name in friends:
    print(name, "pays", each)
