# Write a python script to check whether two given strings are identical, first string
# comes before the second in dictionary order or first string comes after the second
# string in dictionary order using match case statement


# user 2 input sting value
str1=input("Enter a sting value1-")
str2=input("Enter a string value2-:")

match (str1==str2, str1>str2, str1<str2):
    case (True, _ , _):
        print ('Identical Sting')

    case (_ , True , _):
        print ('The  First Sting come before the second string ')
    case (_ , _ , True):
        print ('The First String comes After the second  string ')