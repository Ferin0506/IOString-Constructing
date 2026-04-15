#Create class
class IOString():

    #Constructor to set default value 
    def __init__(self):
        self.str1 = ""

    #Function to get input from user
    def get_string(self):
        self.str1 = input("Enter string: ")

    #Function to print string in upper case 
    def print_string(self):
        print("Result is:",self.str1.upper())

#Object creation 
str1 = IOString()

#Call functions 
str1.get_string()
str1.print_string()
