
# . Write a python program to check whether a given number is positive, negative or
# zero using match case statement

while True:
    print ("\n Check the number")
    print ("1. Positive number")
    print ("2. Negative number")
    print ("3. zero number")
    user_number=input("Enter the number(1,3)")

    match user_number:

        case '1':
            Number=int (input("Enter the number-:"))
            if Number>0:
                print ("positive number")
        case '2':
             Number=int(input("Enter the number-:"))
             if Number<0:
                print ("Negative number")

        case '3':
             Number=int(input("Enter the number-:"))
             if Number==0:
                print ("Zero number") 

        case _:
            print ("Invalid number")     
