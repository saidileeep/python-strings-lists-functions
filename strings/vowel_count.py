name = "i am dileep"
count = 0
for letter in name:
    if letter.lower() in "aeiou":
        count = count+1
        print("Total vowels:", count)
