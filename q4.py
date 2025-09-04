# Write a program which takes a number from user. Print Saurabh Shukla if the number
# is even,

# print Prateek Jain if the number is negative odd number and 

# print Aditya Choudhary if number is positive odd number.

while True:
    print ("\n Name of the person")
    print ("1. saurabh shukla")
    print ("2. prateek Jain")
    print ("3. Aditya choudhary")
    print ("4. Exit")

    Find_Name=input("Enter the person name-:")

    match Find_Name:

        case '1':
            Number=int(input("Enter a number-:"))
            if Number%2==0:
                print ("Saurabh Shukla")
           
        case '2':
            Number=int(input("Enter a number-:"))
            if Number%3==0 :
                print ("Prateek Jain")

        case '3':
            Number=int(input("Enter a number-:"))
            if Number%2!=0 or Number >0:
                print ("Aditya Choudhary")
        case '4':
            print ("Exit....")           
           
        case _:
            print ("Invalid number")   


