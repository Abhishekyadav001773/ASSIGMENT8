# Write a python script to check whether a given year is
# a. Non century leap year
# b. Century leap year
# c. Non century non leap year
# d. Century non leap year



# 
# Year	Divisible by 4	Divisible by 100	Divisible by 400	Leap Year?
# 1600	✅	✅	✅	✅
# 1700	✅	✅	❌	❌
# 1800	✅	✅	❌	❌
# 1900	✅	✅	❌	❌
# 2000	✅	✅	✅	✅



Year= int (input("Enter a year"))

is_Century = Year%100==0
is_divisible_4= Year%4==0
is_divisible= Year%400==0
# match bock start
match (is_Century,is_divisible_4,is_divisible):

    case (True,True,True):
        print (f"{Year} is Century leap year")
    case (True,True,False):
        print (f"{Year} is  Century  non leap year ")
    case (False,True, _):
        print(f"{Year}is Non Century leap year")

    case (False,False, _):
        print (f"{Year}is Non Century NOn Leap year")





