# #
# Write a program to display day name on the basis of user’s liking of a colour. Ask
# user for his favorite colour. User can answer in a sentence like “I like red colour”.
# Assuming all colour name entered by user is in lowercase. Use match case to display
# day name associated with the colour.
# a. Yellow - Monday
# b. Blue - Tuesday
# c. Orange - Wednesday
# d. White - Thursday
# e. Black - Friday
# f. Red - Saturday
# g. All other colours - Sunday
# # 
# # 
 
while True:
    print ("\n color combination to Find out the days")
    print ('1 .Yellow color ')
    print ('2 .Blue color ')
    print ('3 .Orange color ')
    print ('4 .White color ')
    print ('5 .Black color ')
    print ('6 .Red color ')
    print ('7 .All color ')
    
    chose_color=input("Chose  the  Feverate color-:")

    match chose_color:

        case "Yellow":
            print ("Day of Monday")

        case "Blue":
            print("Day of Tuesday")

        case "Orange":
            print("Day of Tuesday")

        case "White":
            print("Day of WednesDay")

        
        case "Black":
            print("Day of Thursday")


        
        case "Red":
            print("Day of Friday")


        
        case _:
            print("Day of Saturday")    