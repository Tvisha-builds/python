# marks=float(input("enter the marks"))
# if(marks>=90):
#     print("grade","A")
# elif(marks>=80 and marks<90):
#     print("grade","B")
# elif(marks>=70 and marks<80):
#     print("grade","C" )
# else:
#     print("grade","D")
# age=int(input("enter the age:"))
# if(age>=18):
#     if(age>80):
#         print("cannot drive")
#     else:
#         print("can drive")
# else:
# first=float(input("enter the first number"))
# second=float(input("enter the second number"))
# third=float(input("enter the third number"))
# if(first>second and first>third):
#     print("first is greatest")
# elif(second>first and second>third):
#     print("second is greatest")
# else:
#     print("third is greatest")
# marks=[67,89,78,89,54]
# print(marks)
# print(type(marks))
# print(len(marks))
# print(marks[3])
# student=["tvisha",99.8,9,"female","mishra",18,2007]
# print(student[1:6])
# print(student)
# list=["laxmi","pratistha","tvisha"]
# list.pop(1)
# print(list)
# tup=(1,2,3,4,5,6)
# print(type(tup))
# print(tup.index(4))
# print(tup.count(4))
# movies=[]
# movie1=input("enter the movie")
# movie2=input("enter the movie name")
# movie3=input("enter the movie name")
# movies.append(movie1)
# movies.append(movie2)
# movies.append(movie3)
# print(movies)
student={
    "name": "tvisha",
    "age": 18,
    "grade": "A",
    "subject": {
        "python": 95,
        "mathematics": 85,
        "psychology": 90
    }
}
print(student.items())