#Common Exception
# int("abc")          # ValueError
# 10 / 0              # ZeroDivisionError
# [1, 2, 3][10]       # IndexError
# {"a": 1}["b"]       # KeyError
# "5" + 5             # TypeError
# undefined_var       # NameError
# open("nofile.txt")  # FileNotFoundError

# Exception handling lets your program deal with errors (like dividing by zero) without crashing.

# try:
#     result=10/0
#     print(result)
# except ZeroDivisionError:
#     print("cannot divide by zero")
# print("program continues")
#----------------------------------------------------------
#3. Multiple except blocks
# try:
#     num=int(input("enter any number:"))
#     print(10/num)
# except ValueError:
#     print("enter valid number")
# except ZeroDivisionError:
#     print("num cannot be zero")

#_____________________________________________________________

#You can catch several types in one block
# except (ValueError, ZeroDivisionError):
#     print("Invalid input")

#_________________________________________________________________
#Getting the error message
# try:
#     x=int("abc")
# except ValueError as e:
#     print("error:",e)

#___________________________________________________________________
#else,finally

# try:
#     num = int(input("Enter a number: "))
# except ValueError:
#     print("Invalid number")
# else:
#     print("You entered", num)     # runs only if NO error happened
# finally:
#     print("Done")                 # ALWAYS runs

#_______________________________________________________________
# Quick reference
#
# Block	Runs when
# try	always first
# except	an error occurs in try
# else	no error occurred
# finally	always, at the end

#___________________________________________________________________
