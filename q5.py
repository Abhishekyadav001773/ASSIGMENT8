# Write a python program to check whether a given string is a multiword string or single
# word string using match case statement


text = input("Enter a string: ").strip()

# Count spaces to determine word type
space_count = text.count(" ")

match space_count:
    case 0:
        print("This is a single-word string.")
    case _:
        print("This is a multi-word string.")
