# 
# 3. Write a menu driven program with the following options:
# a. Check whether a given set of three numbers are lengths of an isosceles
# triangle or not
# b. Check whether a given set of three numbers are lengths of sides of a right
# angled triangle or not
# c. Check whether a given set of three numbers are equilateral triangle or not
# d. Exit.

while True:
    print("\nMenu:")
    print("a. Check for Isosceles Triangle")
    print("b. Check for Right-Angled Triangle")
    print("c. Check for Equilateral Triangle")
    print("d. Exit")

    choice = input("Enter your choice (a/b/c/d): ")

    match choice:
        case 'a':
            print("Enter three side lengths:")
            a = float(input("Side 1: "))
            b = float(input("Side 2: "))
            c = float(input("Side 3: "))
            if (a == b or b == c or a == c) and (a + b > c and b + c > a and a + c > b):
                print("It is an Isosceles Triangle.")
            else:
                print("It is NOT an Isosceles Triangle.")

        case 'b':
            print("Enter three side lengths:")
            x = float(input("Side 1: "))
            y = float(input("Side 2: "))
            z = float(input("Side 3: "))
            sides = sorted([x, y, z])
            if sides[0]**2 + sides[1]**2 == sides[2]**2:
                print("It is a Right-Angled Triangle.")
            else:
                print("It is NOT a Right-Angled Triangle.")

        case 'c':
            print("Enter three side lengths:")
            p = float(input("Side 1: "))
            q = float(input("Side 2: "))
            r = float(input("Side 3: "))
            if p == q == r:
                print("It is an Equilateral Triangle.")
            else:
                print("It is NOT an Equilateral Triangle.")

        case 'd':
            print("Exiting the program. Goodbye!")
            break

        case _:
            print("Invalid choice. Please select a valid option.")
