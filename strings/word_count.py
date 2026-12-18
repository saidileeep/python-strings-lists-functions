sentence = input("Enter a sentence: ")

words = sentence.split()
characters = sentence.replace(" ", "")

print("Number of words:", len(words))
print("Number of characters:", len(characters))
