try:
    number=int(input("enter a number:"))


except ValueError:
    print("invalid input! please enter a number:")


else:
    print("entered number:",number)


finally:
    print("program execution completed:")
    

