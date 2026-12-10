# this is my first day of python progrramming
print("hello world",56)
print(9)
print(9*9)
print("hey i am a dangerous girl \n but a kind one")

# --------calculator--------

a=int(input("enter the first number:"))
b=int(input("enter the second number:"))
print("the sum of two numbers is ",a+b)
print("the difference of two numbers is ",a-b)
print("the product of two numbers is",a*b)
print("the division of both numbers is",a/b)

# another way  
a=36
b=6
print("the value of ",a,"+  ",b,"is",a+b)
print("the value of ",a,"-  ",b,"is",a-b)
print("the value of ",a,"*  ",b,"is",a*b)
print("the value of ",a,"/ ",b,"is",a/b)

# ------typecasting-------
string="56"
num=67
a=int(string)
b=a+num
print("the sum of both values is ",b)
# -------implicit type conversion--------
a=5
b=2
print("the division of both numbers is ",a//b)
# ---------taking user input---------
a=(input("enter the first character:"))
b=(input("enter the second character:"))
print(a[0])
print(b[0])
print(a[1])
print(b[1])
print(a[2])
print(b[2])
print("the type of a is ",type(a))
print("the type of b is ",type(b))
# --------looping through a string ---------
name=input("enter your name;")
for i in name:
    print(i)
# -------string methods --------
# *****upper()******
str1="hello world"
print(str1.upper())
# ******isupper()******
str1="hello world"
str2=str1.swapcase()
print(str2.isupper())
# ******lower()******
str1="HEloo wOrld"
print(str1.lower())
# ******strip()******
str1="     hello tvisha    "
print(str1.strip())
# *******rstrip()******
str1="????who are you????"
print(str1.rstrip("?"))
# ********replace()******
truth="tvisha is the ceo of a multi million dollar company at the age of 25"
truth1=truth.capitalize()
print(truth1.replace("million","billion"))
# ******split()*******
str="1,2,3,4"
print(str.split(","))
# *********center()********
str1="this is my empire"
str2=str1.title()
print(str2.center(70))
# *******isspace()********
str1="        "
print(str1.isspace())






