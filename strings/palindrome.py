name = input("enter word:")
word = name.lower()
reverse = word[::-1]
if word == reverse:
    print("it is a palindrome")
else:
    print("it is not a palindrome")
