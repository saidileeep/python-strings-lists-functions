numbers = [ ]
 
for i in range (5):
    num=int(input("enter a number"))

    numbers.append(num)

    total = sum(numbers)
    aversge= total / 5
    maximum = max(numbers)
    minimum = min(numbers)

    print("Numbers:",numbers)
    print("Sum:", total)
    print("Average:", aversge)
    print("Maximum:",maximum)
    print("Minimum:",minimum) 
