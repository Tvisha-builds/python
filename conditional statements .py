# n=int(input("enter the number"))
# if n%5==0 and n%11==0:
#     print("the number is divisible by 5 and 11")
# else:
#     print("the number is not divisible by 5 and 11")

#to check both are identical or not

# a=int(input("enter the first number"))
# b=int(input("enter the second number"))
# if a==b:
#     print("the numbers are identical")
# else:
#     print("the numbers are not identical")

#check wheather the person is valid for vote or not
# age=int(input("enter the age of person:"))
# if age>=18:
#     print("person is valid for vote")
# else:
#     print("person is not valid for vote")

#find the smallest number




# #find out profit or loss
# cp=float(input("enter the cost price"))
# sp=float(input("enter the selling price"))
# if sp>cp:
#     print("the seller is in profit")
# else:
#     print("the seller is in loss")

#WAP to accept three numbers and find out largest number
# a=int(input("enter the first number"))
# b=int(input("enter the second number"))
# c=int(input("enter the third number"))
# if a>b and a>c:
#     print("the largest number is ",a)
# elif b>a and b>c:
#     print("the largest number is ",b)
# else:
#     print("the largest number is",c)

#to check year is leap year or not
# year=int(input("enter the year:"))
# if year%4==0 and year%100!=0 or year%400==0:
#     print("the year is a leap year")
# else:
#     print("the year is not a leap year")

M=float(input("enter the marks of student"))
if M<50:
    print("the student is fail")
elif M>50 and M<=54:
    print("the student has passed with D grade")
elif M>54 and M<=64:
    print("the student has passed with C grade")
elif M>64 and M<=74:
    print("the student has passed with B grade")
elif M>=75 and M<=84:
    print("the student has passed with A grade")
else:
    print("the student has passed with S grade")