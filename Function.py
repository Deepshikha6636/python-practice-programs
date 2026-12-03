# def add(a, b):#a,b are the parameters
#     print(a + b)
#
# add(10, 5)#10,5 are the arguments
# #_________________________________________________________
# def min_max(numbers):
#     return min(numbers), max(numbers)
#
# low, high = min_max([10, 5, 25, 8])
# print(low, high)       # 5 25
#
# #___________________________________________________________
# #If you don’t pass a value, the default is used. Parameters with defaults must come after those without:
# def greet(message="Hello", name):   # SyntaxError
#     ...

# def student_info(name, age, course):
#     print(name, age, course)
# student_info("Amit", course="Python", age=20)      # positional first, then keyword

# def greet(name, message="Hello"):
#     print(message, name)
#
# greet("Amit")               # Hello Amit
# greet("Amit", "Good morning")   # Good morning Amit
#______________________________________________________________________
# def greet(name, message="Hello"):
#     print(f"{message},{name}")
#
# greet("Amit")               # Hello Amit
# greet("Amit", "Good morning")   # Good morning Amit
# #______________________________________________________________________
# # Python collects the extra positional arguments into a tuple called args.
# def show(*names):
#    for name in names:
#         print(name)
#
# show("Amit", "Riya", "Neha")
#
# #____________________________________________________________________________________
# # Python collects the extra keyword arguments into a dictionary called kwargs,
# #which you can loop over with .items() like in your dictionary programs.
# def show_info(**kwargs):
#     print(kwargs)    # {'name': 'Amit', 'age': 20, 'city': 'Pune'}
#     for key, value in kwargs.items():
#         print(key, ":", value)
#
# show_info(name="Amit", age=20, city="Pune")
# #Output   # {'name': 'Amit', 'age': 20, 'city': 'Pune'}
#     # name : Amit
#     # age : 20
#     # city : Pune
# #_______________________________________________________________________________________________
# def demo(a, b, *args, **kwargs):
#     print("a:", a)
#     print("b:", b)
#     print("args:", args)
#     print("kwargs:", kwargs)
#
# demo(1, 2, 3, 4, 5, x=10, y=20)
#
# Output
# a: 1
# b: 2
# args: (3, 4, 5)
# kwargs: {'x': 10, 'y': 20}
# #______________________________________________________________________________________________
# def add(a, b, c):
#     return a + b + c
#
# nums = [1, 2, 3]
# print(add(*nums))        # 6  (same as add(1, 2, 3))
#
# data = {"a": 1, "b": 2, "c": 3}
# print(add(**data))       # 6  (same as add(a=1, b=2, c=3))
#______________________________________________________________________________________________

# #Function return mulptiple value
# def min_max(numbers):
#     return min(numbers), max(numbers)
#
# result = min_max([10, 5, 25, 8])
# print(result)          # (5, 25)
# print(type(result))    # <class 'tuple'>

#_______________________________________________________________________________
#Function calling another function
# def square(n):
#     return n * n
#
# def sum_of_squares(a, b):
#     return square(a) + square(b)    # calls square() twice
#
# print(sum_of_squares(3, 4))         # 25

#__________________________________________________________________________________

#11.Lambda functions
# Lambda functions are small, one-line, anonymous functions.
# lambda parameters: expression

# square=lambda n:n*n
# print(square(5))

# This is same as
# def square(n):
#     return n * n

#____________________________________________________________________________________________
#Lambda with muptile parameters
# add=lambda a,b:a+b
# print(add(5,4))
#
# greet=lambda name,msg="hello":f"{name},{msg}"
# print(greet("amit"))

#____________________________________________________________________________

#Map function
# map() applies a function to every item in an iterable and gives back the results.

# def square(n):
#     return n * n
#
# print(list(map(square, [1, 2, 3, 4])))   # [1, 4, 9, 16]

#______________________________________________________________________________

# numbers = [1, 2, 3, 4, 5]
#
# result = map(lambda n: n * 2, numbers)
# print(result)          # <map object at 0x...>
# print(list(result))    # [2, 4, 6, 8, 10]

#_____________________________________________________________________________
#List comprehension
# numbers = [1, 2, 3, 4, 5, 6]
# even_squares = [n ** 2 for n in numbers if n % 2 == 0]
# labels=["even" if n%2==0 else "odd" for n in numbers]
# print(labels)
#_____________________________________________________________________________

#Dictionary comprehension
numbers = [1, 2, 3, 4, 5, 6]
# labels={n:n**2 for n in numbers if n%2==0}
# print(labels)

# labels={n:"even" if n%2==0 else "odd" for n in numbers}
# print(labels)

#__________________________________________________________________________________

