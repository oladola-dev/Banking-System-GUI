# print("Hello World ✅")
# print("*" * 10) 



# students_count = 1000
# rating = 4.99
# is_published = False
# course_name = "Python"    #Single line
# course_name = """"Python, Javascript, R"""      #Multiple lines

# x, y = 1, 2




# students_count = 1000
# print(type(students_count))  # ✅ Output: <class 'int'>


# age = 20
# age = "Python"
# print(age)

# course = "Python Programming"
# print(len(course))
# print(course[0])
# print(course[0: ])
# print(course[-1])
# print(course[0:3])
# print(course[7:])
# print(course[7:14])

# print(id(course))
# print(id(course[0]))

# messaage = "Python \"Programming"
# mess = "Python \nProgramming"
# message = "Python \\Programming"
# messa = """Python
# Programming"""
# print(messaage)
# print(message)
# print(mess)
# print(messa)

# first = "Olalekan"
# last = "Olayinka"

# full = first + " " + last
# ful = f"{first} {last}"
# print(full)
# print(ful)

# cause = "Python Programming"
# print(cause.upper())
# print(cause.lower())
# print(cause.title())
# print(cause.strip())
# print(cause.find("pro"))
# print(cause.replace("P", "-"))
# print(cause.find("Pro"))
# print(cause.replace("p", "-"))
# print("programming" in cause)
# print("programming" not in cause)


# x = 10
# x = 0b10
# print(bin(x))

# x = 0x12c
# print(x)
# print(hex(x))

# a + bi
# x = 1 + 2j
# print(x)


# CONVERSION
# x = input("x: ")

# print(int(x))
# print(float(x))
# print(bool(x))

# age = 22
# if age >= 18:
#     print("Adult")
# elif age >= 13:
#     print("Teenager")
# else:
#     print("Child")
    
    
#     print("All done!")


# x = 3
# if x > 1:
#    print("pass")
# else:
#     print("fail")


# name = " "
# if not name.strip():
#     print("Name is empty")
    
# age = 22
# if 18 <= age < 65:
#     message = "Eligible"
    
# else:
#     message = "Not Eligible"
    
#     message = "Eligible"if age>= 18 else "Not Eligible"
# print(message)


# LOOP
#FOR LOOP
# for x in "Python":
#     print(x)
    
    
# for y in ['a', 'b', 'c']:
#     print(y)

# for x in range(5):
#     print(x)

# for x in range(2, 5):
#     print(x)

# for x in range(0, 10, 2):
#     print(x)
#Range does not return a list of object

# print(range(5))
# print(type(range(5)))
# print([1, 2, 3, 4, 5])

# names = ["John", "mary"]
# for name in names:
#     found = False
#     if name.startswith("J"):
#         print("Found")
#         found = True
#         break
# if not found:
#     print("Not found")


#   Python FOR LOOP
# names = ["John", "mary"]
# for name in names:
#     if name.startswith("J"):
#         print("Found")
#         break
# else:
#     print("Not found")


#WHILE LOOP
# guess = 0
# answer = 5

# while answer != guess:
#     guess = int(input("Guess: "))


#FUNCTION
# def  increement(number, by):
#     return (number, number + by)

# print(increement(2, 3))

# def  increement(number: int, by = 1):
#     return (number, number + by)

# print(increement(2))

# def  increement(number: int, by: int = 1) -> tuple:
#     return (number, number + by)

# print(increement(2))

#When having astericks before a number, python sees it as a TUPLE
# def multiply(*list):
#        print(list)
    
    
# multiply ([1,2,3,4,5])

# def multiply(*live):
#     total = 1
#     for number in live:
#         total *= number
#     return total
    
    
# print(multiply(2, 3, 4, 5))

# def save_user(**user):
#     print(user)
    
# save_user(id=1, name="admin")

# def save_user(**user):
#     print(user["id"])
    
# save_user(id=1, name="admin")

# def save_user(**user):
#     print(user["name"])
    
# save_user(id=1, name="admin")


        #SCOPE
# message = "a"

# def greet():
    
#     print(message)
    
# greet()


# message = "a"

# def greet():
    
#     print(message)
    
# greet()

# def greet():
#     global message
#     message = "b"
   
    
# greet()
# print(message)


# def multiply(*numbers):
#     total = 1
#     for number in numbers:
#         total *= number
#     return total


# print("start")
# print(multiply(1, 2, 3))
# print("finish")

    #EXERCISE ON FIZZBUZZ
# def fizzBuzz(number):
#     if number % 3 == 0 and number % 5 == 0:
#         return "fizzBuzz"
#     elif number % 3 == 0:
#         return "fizz"
#     elif number % 5 == 0:
#         return "buzz"
#     else:
#         return number
# print(fizzBuzz(3))   # Output: fizz
# print(fizzBuzz(5))   # Output: buzz
# print(fizzBuzz(15))  # Output: fizzBuzz
# print(fizzBuzz(7))   # Output: 7

# def fizzBuzz(number):
#     if number % 3 == 0 and number % 5 == 0:
#         return "fizzBuzz"
#     elif number % 3 == 0:
#         return "fizz"
#     elif number % 5 == 0:
#         return "buzz"
#     else:
#         return number

# # Interactive part
# try:
#     user_input = int(input("Enter a number: "))
#     result = fizzBuzz(user_input)
#     print("Result:", result)
# except ValueError:
#     print("Please enter a valid integer.")


def fizzBuzz(number):
    if number % 3 == 0 and number % 5 == 0:
        return "fizzBuzz"
    elif number % 3 == 0:
        return "fizz"
    elif number % 5 == 0:
        return "buzz"
    else:
        return number

# Continuous loop until user quits
while True:
    user_input = input("Enter a number (or type 'quit' to exit): ").strip().lower()
    
    if user_input in ['quit', 'exit']:
        print("Goodbye!")
        break

    try:
        number = int(user_input)
        result = fizzBuzz(number)
        print("Result:", result)
    except ValueError:
        print("Invalid input. Please enter a valid integer.")

