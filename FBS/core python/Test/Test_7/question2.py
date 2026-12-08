 #Write a Python program that takes a list of strings as input and
# returns a new list containing the uppercase versions of the strings
# using list comprehension.

strings = input("Enter a list of strings separated by commas: ").split(",")
uppercase_strings = [s.upper() for s in strings]
print("Original strings:", strings)
print("Uppercase strings:", uppercase_strings)