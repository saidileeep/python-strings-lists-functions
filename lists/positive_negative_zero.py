numbers = [10, -5, 0, 8, -3, 0, 6]

positive = []
negative = []
zero = []

for num in numbers:
    if num > 0:
        positive.append(num)
    elif num < 0:
        negative.append(num)
    else:
        zero.append(num)

print("Positive numbers:", positive)
print("Negative numbers:", negative)
print("Zero values:", zero)
