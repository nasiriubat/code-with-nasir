def split(bill, friends):
    if bill > 100:
        bill = bill * 0.9
    return bill / len(friends)


print(split(84, ["Milan", "Omar", "Leo", "Sam"]))
print(split(120, ["Milan", "Omar"]))
