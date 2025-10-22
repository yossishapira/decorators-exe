# q1
# def beginning_and_end(func):
#     def wrapper():
#         print("Before running the function")
#         func()
#         print("After the function runs")
#     return wrapper
# @beginning_and_end
# def say_whee():
#     print("whee")
# say_whee()

# q2
# import time
# def running_time(func):
#     def wrapper():
#         start = time.time()
#         func()
#         print("Running time: " ,time.time() - start)
#     return wrapper
# @running_timeirator
# def counting():
#     for i in range(1000):
#         print(i, end=" ")
# counting()

# q3
# def printing_arguments(func):
#     def wrapper(*Argument):
#         print("The arguments passed to the function are: ", *Argument)
#         func()
#     return wrapper

# @printing_arguments
# def numbers(*number):
#     return number  
# numbers(1,2,3)

# q4
# def upeer_case(func):
#     def wrapper(string):
#         if isinstance(string, str):
#             print(string.upper())
#         else:
#             print(string)
#     return wrapper

# @upeer_case
# def users(name):
#     return name
# users(5)
# users("yossi")
# users(True)
        
# Q5
# def number_of_readings(func):
#     count = 0
#     def wrapper(x):
#         nonlocal count
#         count +=1
#         print("This is a function call number:", count)
#     return wrapper

# @number_of_readings
# def users(name):
#     return name
# users("avi")
# users("yossi")
# users("david")

