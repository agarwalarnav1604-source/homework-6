char = input("Enter a character: ")

# Check if the input is exactly one character and is an alphabet
if len(char) == 1 and char.isalpha():
    print("it is an alphabet")
else:
    print("t is NOT an alphabet.")