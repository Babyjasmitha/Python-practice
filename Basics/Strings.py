name = input("Enter the name")
#To find length of the string
print(len(name))
#to find the occurence of any letter or space in the string .find  
#and it finds the first occurence of the element or letter or space
print(name.find("a"))
#to capitilize the string - means capitilizes only the first letter of the first word in the string
print(name.capitalize())
#to convert the word into upper case
print(name.upper())
#to convert the word into lower case
print(name.lower())
#checks if the string contains all numbers or not , it gives true only if the whole string is of numbers
print(name.isdigit())
#checks if the striing contains all alphabets or not , it gives true only if the whole string is of alphabets
print(name.isalpha())
#to replace a letter 
print(name.replace("-"," "))