# Write a program which takes user’s age and display the category of person. Age
# below 10 years- Kid, Age below 20 - Teen, Age below 40 - young, Age below 60 -
# Experienced, Age above or equal 60 - Senior Citizen.

while True:
    print ("\n calculate the person age")
    print ("1. below 10 years-:")
    print ("2.  age below 20-:")
    print ("3. age below 40-:")
    print ("4. age below 60-:")
    print ("5. age above or equal 60")
    print ("6. Exit")

    choice= input("Enter the person age(1.5)-:")

    match choice:

        case "1":
            Person_age=int (input("Enter a person age-:"))
            if Person_age>0 or Person_age<10:
                print ("Person is Kid")

        case "2":
            Person_age=int (input("Enter a person age-:"))
            if Person_age>10 or Person_age<20:
                print ("Person is Teen")

        case "3":
            Person_age=int (input("Enter a person age-:"))
            if Person_age>20 or Person_age<40:
                print ("Person is Young")

        case "4":
            Person_age=int (input("Enter a person age-:"))
            if Person_age>40 or Person_age<60:
                print ("Person is Experiences ")

        case "5":
            Person_age=int (input("Enter a person age-:"))
            if Person_age>=60:
                print ("Person is  Senior Citizen")

        case "6":
            print ("Invalid number")       