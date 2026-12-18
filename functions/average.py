def calculate_average(numbers):
    total = sum(numbers)
    average = total / len(numbers)
    return average


numbers = []

n = int(input("How many numbers do you want to enter? "))

for i in range(n):
    num = int(input("Enter a number: "))
    numbers.append(num)

if len(numbers) > 0:
    print("Average:", calculate_average(numbers))
else:
    print("No numbers entered")
