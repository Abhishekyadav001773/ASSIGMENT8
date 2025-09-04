# Write a menu driven program to perform following operations - Addition, Subtraction, Multiplication, Division 
while True:
    print ("\n calculation")
    print ("1 Addition")
    print ("2 Subtraction")
    print ("3 Multiplication")
    print ("4 Division")
    print ("5 Exit")

    choice=input("Enter a the number at (1,5)")
    match choice:

     case "1":
         Number1=float(input("Enter a number1-:"))
         Number2=float(input("Enter a number2-:"))
         print ("Result",Number1+Number2)

     case "2":
          Number1=float(input("Enter a number1-:"))
          Number2=float(input("Enter a number2-:"))
          print ("Result",Number1-Number2)
  
     case "3":
          Number1=float(input("Enter a number1-:"))
          Number2=float(input("Enter a number2-:"))
          print ("Result",Number1*Number2)

     case "4":
          Number1=float(input("Enter a number1-:"))
          Number2=float(input("Enter a number2-:"))
          print ("Result",Number1/Number2)

     case _:
            print ("Invalid input")


    