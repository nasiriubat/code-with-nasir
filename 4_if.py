bill = float(input("Bill: "))
friends = ["Milan", "Omar", "Leo", "Sam"]

if bill > 100:
    bill = bill * 0.9
    print("10% off:", bill)

each = bill / len(friends)
for name in friends:
    print(name, "pays", each)
