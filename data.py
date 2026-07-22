            #PYTHON DATA STRUCTURES
            #LIST
# letter = ["a", "b", "c"]
# matrix = [[0, 1], [2, 3]]
# zeros = [0] * 5
# combined = zeros + letter
# numbers = list(range(20))
# print(numbers)
# chars = list("Hello World")
# print(len(chars))


# letters = ["a", "b", "c", "d"]
# letters[0] = "A"
# print(letters[0:3])
# print(letters[:3])
# print(letters[::2])

# numbers = list(range(20))
# print(numbers[::2])
# print(numbers[::-1])


            #LIST UNPACKING
# numbers  = [1, 2, 3, 4, 4, 4, 4]
# first, second, *others = numbers
# print(first)
# print(second)
# print(others)


# numbers  = [1, 2, 3, 4, 4, 4, 4]
# first, *others, last = numbers
# print(first)
# print(last)
# print(others)


# letters = ["a", "b", "c"]
# for letter in letters:
#     print(letter)
    
# letters = ["a", "b", "c"]
# items = (0, "a")
# for letter in enumerate(letters):
#     print(letter[0], letter[1])


# letters = ["a", "b", "c"]
# items = (0, "a")
# index, letter = items
# for index, letter in enumerate(letters):
#     print(index, letter)

    #ADDING OR REMOVING ITEMS FROM THE LIST
# letters = ["a", "b", "c"]
    #Add
# letters.append("d")
# letters.insert(0, "-")
# print(letters)

    #Remove
# letters.pop(1)
# letters.remove("b")
# del letters[0:2]
# letters.clear()
# print(letters)

    #Getting Index
# letters = ["a", "b", "c"]
# print(letters.count("d"))
# if "d" in letters:
#     print(letters.index("d"))


    #Sorting
# numbers = [3, 51, 2, 8, 6]
# numbers.sort()
# print(numbers)

# numbers = [3, 51, 2, 8, 6]
# # numbers.sort(reverse=True)
# print(sorted(numbers, reverse=True))
# print(numbers)

# items = [
# ("Product1", 10),
# ("Product2", 9),
# ("Product3", 12),
# ]

# def sort_item(item):
#     return item[1]


# items.sort(key=sort_item)
# print(items)

# items = [
# ("Product1", 10),
# ("Product2", 9),
# ("Product3", 12),
# ]


# items.sort(key=lambda item:item[1])
# print(items)


# items = [
# ("Product1", 10),
# ("Product2", 9),
# ("Product3", 12),
# ]


# prices = []
# for item in items:
#     prices.append(item[1])
# print(prices)


# items = [
# ("Product1", 10),
# ("Product2", 9),
# ("Product3", 12),
# ]


# x = map(lambda item: item[1], items)
# for item in x:
#     print(item)


# items = [
# ("Product1", 10),
# ("Product2", 9),
# ("Product3", 12),
# ]


# prices = list(map(lambda item: item[1], items))
# print(prices)


    #FILTER
# items = [
# ("Product1", 10),
# ("Product2", 9),
# ("Product3", 12),
# ]


# x = list(filter(lambda item: item[1] >=10, items))
# print(x)

    #LIST COMPRHENSION
# items = [
# ("Product1", 10),
# ("Product2", 9),
# ("Product3", 12),
# ]

# prices = list(map(lambda item: item[1], items))
# prices = [item[1] for item in items]

# filtered = list(filter(lambda item: item[1] >=10, items))
# filtered = [item for item in items if item[1] >=10]



#LIST
# list1 = [1, 2, 3]
# list2= [10, 20, 30]

# print(list(zip("abc", list1, list2)))



        #STACKS  [LIFO = LAST IN FIRST OUT]
# browsing_session = []
# browsing_session.append(1)
# browsing_session.append(2)
# browsing_session.append(3)
# print(browsing_session)
# last = browsing_session.pop()
# print(last)
# print(browsing_session)
# print("redirect", browsing_session[-1])
# if not browsing_session:
#     print("disable")

        #QUEUE [FIFO = FIRST IN FIRST OUT]
# from collections import deque
# deque = deque([])
# deque.append(1)
# deque.append(2)
# deque.append(3)
# deque.popleft()
# print(deque)

        #TUPLES
# point = (1, 2, 3)
# print(point[0:2])
# x, y, z = point
# if 10 in point:
#     print("exist")

        # SWAPPING VARIABLES
# x = 10
# y = 11

# z = x
# x = y
# y = z

# x, y = y, x

# print("x", x)
# print("y", y)


        #ARRAYS
# from array import array

# numbers = array("i", [1, 2, 3])
# numbers[0] = 5

        #SETS
# numbers = [1,1,2,3,4,]
# first = set(numbers)
# second = {1,5}

# print(first | second)
# print(first & second)
# print(first - second)
# print(first ^ second)

# if 1 in first:
#     print("Yes")


        #DICTIONARY
# point = {"x": 1, "y": 2}
# point = dict(x = 1, y = 2)
# point["x"] = 10
# point["z"] = 20
# print(point.get("a"))
# del point["x"]
# print(point)

# for x in point:
#     print(x)
# for key in point:
#     print(key, point[key])
    
# for x in point.items():
#         print(x)
        
# for key, value in point.items():
#     print(key, value)

# values = []
# for x in range(5):
#     values.append(x * 2)
    #OR
    # values = [x * 2 for x in range(5)]
# values ={x * 2 for x in range(5)}
                #OR
                
# values = {}
# for x in range(5): 
#     values[x] = x * 2
                   
# values ={x: x * 2 for x in range(5)}
# print(values)


# GENERATOR OBJECT
# from sys import getsizeof


# values = (x * 2 for x in range(1000))
# print("gen:", getsizeof(values))

# values = [x * 2 for x in range(100000)]
# print("list:", getsizeof(values))


    #UNPACKING
# numbers = [1, 2, 3]
# print(numbers)
# print(1, 2, 3)
# print(*numbers)

# values = list(range(5))
# values = [*range(5), *"Hello"]
# print(values)

# first = [1, 2]
# second = [3]
# values = [*first, "a", *second, *"Hello"]
# print(values)

# first = {"x": 1}
# second = {"x": 10, "y": 2}
# combined = {**first, **second, "z": 1}
# print(combined)

        #EXERCISE
# from pprint import pprint 
# sentence = "This is a common interview question"
# char_frequency = {}
# for char in sentence:
#     if char in char_frequency:
#         char_frequency[char] += 1
#     else:
#         char_frequency[char] = 1

# char_frequency_sorted = sorted(char_frequency.items(),
#                                key = lambda kv: kv[1],
#                                reverse= True)

# print(char_frequency_sorted[0])
# print(char_frequency_sorted[3])
# print(char_frequency_sorted[7])



    #EXECUTIONS
# try:
#     age = int(input("Age "))
# except ValueError as ex:
#     print("You didn't enter a valid age.")
#     print(ex)
#     print(type(ex))
# else:
#     print("No exceptions were thrown")
# print("Execution continues.")


# try:
#     file = close("data.py")
#     age = int(input("Age: "))
#     xfactor  =10/age
# except(ValueError, ZeroDivisionError):
#     print('You didn't enter a valid age.)
# else:
#     print("No exceptins were thrown.")
# finally:
#     file.close()

# try:
#     with open("data.py") as file:   # file auto-closes
#         age = int(input("Age: "))
#         xfactor = 10 / age
# except (ValueError, ZeroDivisionError):
#     print("You didn't enter a valid age.")
# except FileNotFoundError:
#     print("data.py not found!")
# else:
#     print("No exceptions were thrown.")

# file = None   # define first

# try:
#     file = open("data.py")   # try to open
#     age = int(input("Age: "))
#     xfactor = 10 / age
# except (ValueError, ZeroDivisionError):
#     print("You didn't enter a valid age.")
# except FileNotFoundError:
#     print("data.py not found!")
# else:
#     print("No exceptions were thrown.")
# finally:
#     if file is not None:   # only close if it was opened successfully
#         file.close()



# try:
#     with open("data.py") as file:
#         print("File opened.") 
          
#     age = int(input("Age: "))
#     xfactor = 10 / age
# except (ValueError, ZeroDivisionError):
#     print("You didn't enter a valid age.")
# else:
#     print("No exceptions were thrown.")

# try:
#     with open("data.py") as file:
#         print("File opened.")
#         # you could also read from file here if needed
#         # e.g., content = file.read()

#     age = int(input("Age: "))
#     xfactor = 10 / age
# except (ValueError, ZeroDivisionError):
#     print("You didn't enter a valid age.")
# except FileNotFoundError:
#     print("data.py not found!")
# else:

#     print("No exceptions were thrown.")



            #RAISING ECEPTION
# def calculator_xfactor(age):
#     if age <= 0:
#         raise ValueError("Age cannot be 0 or less.")
#     return 10/ age


# try:
    
#     calculator_xfactor(-1)
# except ValueError as error:
#     print(error)




# from timeit import timeit

# code1 = """
# def calculator_xfactor(age):
#     if age <= 0:
#         raise ValueError("Age cannot be 0 or less.")
#     return 10/ age


# try:
    
#     calculator_xfactor(-1)
# except ValueError as error:
#     print(error)
#     """
# print("first code=", timeit(code1, number=10000))


# from timeit import timeit

# code1 = """
# def calculator_xfactor(age):
#     if age <= 0:
#         raise ValueError("Age cannot be 0 or less.")
#     return 10/ age


# try:
    
#     calculator_xfactor(-1)
# except ValueError as error:
#     pass
#     """
# # print("first code=", timeit(code1, number=10000))


# from timeit import timeit
# code2 = """
# def calculate_xfactor(age):
#     if age <= 0:
#         return None
#     return 10/ age


  
# xfactor = calculate_xfactor(-1)
# if xfactor == None:
#     pass
#     """

# print("first code=", timeit(code1, number=10000))
# print("second code=", timeit(code2, number=10000))


        #CLASSES
# x = 1
# print(type(x))

# Class: blueprint for creating new objects
#Objects: instance of a classs

# class Point:
#     def draw(self):
#         print("draw")
        
# point = Point()
# print(type(point))
# print(isinstance(point, Point))
# print(isinstance(point, int))

        #CONSTRUCTOR
# class Point:
#     def __init__(self, x, y):
#       self.x = x
#       self.y = y
        
#     def draw(self):
#         print(f"Point (self{self.x}, {self.y})")   
#         # print("draw")
        
        
# point = Point(1, 2)
# point.draw()
# # print(point.x)


        #CLASS vs INSTANCE ATTRIBUTE
# class Point:
#     default_color = "red"
#     def __init__(self, x, y):
#       self.x = x
#       self.y = y
        
#     def draw(self):
#         print(f"Point (self{self.x}, {self.y})")   
#         # print("draw")
        
        
# point = Point(1, 2)
# print(point.default_color)

# point.draw()

# another = Point(3, 4)
# another.draw()




        #CLASS vs INSTANCE METHODS   
# class Point:
#     default_color = "red"

#     def __init__(self, x, y):
#         self.x = x
#         self.y = y

#     @classmethod
#     def zero(cls):
#         return cls(0, 0)

#     def draw(self):
#         print(f"Point ({self.x}, {self.y})")

# point = Point.zero()
# point.draw()


        #MAGIC METHODS  __init__  & __self__
# class Point:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y


#     def __str__(self):
#         return f"({self.x}, {self.y})"

#     def draw(self):
#         print(f"Point ({self.x}, {self.y})")

# point = Point(1, 2)
# print(point)


            #COMPARING OBJECTS

# class Point:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y


#     def __eq__(self, other):
#         return self.x == other.x and self.y == other.y
    
#     def __gt__(self, other):
#         return self.x > other.x and self.y > other.y

# point = Point(10, 20)
# other = Point(1, 2)
# print(point == other)
# print(point > other)
# print(point < other)



        #PERFOMRING ARITHMETIC OPERATOR
# class Point:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y


#     def __add__(self, other):
#         return Point(self.x + other.x, self.y + other.y)
    

# point = Point(10, 20)
# other = Point(1, 2)
# combined = point + other
# print(combined.x)



        #MAKING CUSTOM CONTAINER
# class  TagCloud:
#     def __init__(self):
#         self.tags = {}
        
#     def add(self, tag):
#         self.tags[tag] = self.tags.get(tag, 0) +1
        
        
#     def __getitem__(self, tag):
#         return self.tags.get(tag, 0)
        
        
#     def __setitem(self, tag, count):
#         self.tags[tag] = count
        
#     def __len__(self):   
#         return len(self.tags)
    
#     def __iter__(self):
#         return iter(self.tags)
        
# cloud = TagCloud()
# cloud["python"]
# len(cloud)
# cloud.add("python")
# cloud.add("python")
# cloud.add("python")
# print(cloud.tags)


#                 #PRIVATE MEMBERS
# class TagCloud:
#     def __init__(self):
#         self.__tags = {}

#     def add(self, tag):
#         tag = tag.lower()
#         self.__tags[tag] = self.__tags.get(tag, 0) + 1

#     def __getitem__(self, tag):
#         return self.__tags.get(tag.lower(), 0)

#     def __setitem__(self, tag, count):
#         self.__tags[tag.lower()] = count

#     def __len__(self):
#         return len(self.__tags)

#     def __iter__(self):
#         return iter(self.__tags)



# cloud = TagCloud()
# # print(cloud.__dict__)
# print(cloud._TagCloud__tags)

# # print(cloud.__tags)
# # cloud.add("Python")
# # cloud.add("python")
# # cloud.add("PYTHON")

# # # print(cloud.tags)       # ✅ {'python': 3}
# # print(cloud["PYTHON"])  # ✅ 3



        #PROPERTIES
# class product:
#     def __init__(self, price):
#         self.price = price
        
#     @property  
#     def price(self):
#         return self.__price
    
#     @price.settter
#     def price(self, value):
#         if price < 0:
#             raise ValueError("Price cannot be negative.")
#         self.__price = value      

        
# product = Product(10)
# print(product.price)


# class Product:
#     def __init__(self, price):
#         self.price = price  # calls the setter

#     @property
#     def price(self):
#         return self.__price

#     @price.setter
#     def price(self, value):
#         if value < 0:
#             raise ValueError("Price cannot be negative.")
#         self.__price = value


# product = Product(10)
# print(product.price)   # ✅ 10



        #INHERITANCE
# class Animal:
#     def __init__(self):
#         self.age = 1
        
        
#     def eat(self):
#         print("eat")
        
#  #Animal: Parwnt, Base
#  #Mammal: Child, Sub       
# class Mammal(Animal):
#     def walk(self):
#         print("walk")
        
        
# class Fish(Animal):
#     def swim(self):
#         print("swim")
        
# m = Mammal()
# m.eat()
# print(m.age)



        #METHOD OVERRDING
# class Animal:
#     def __init__(self):
#         print("Animal Constructor")
#         self.age = 1
        
        
#     def eat(self):
#         print("eat")
        
    
# class Mammal(Animal):
#     def __init__(self):
#         print("Mammal Constructor")
#         self.weight = 2
#         super().__init__()
        
#     def eat(self):
#         print("walk")
        
        
# m = Mammal()
# print(m.age)
# print(m.weight)



        #MULTILEVEL INHERITANCE
# class Employee:
#     def greet(self):
#         print("Employee Greet")
        
    
# class Person:
#     def greet(self):
#         print("Person Greet")
        
# class Manager(Person, Employee):
#     pass

# manager = Manager()
# manager.greet()


# class Flyer:
#     def fly(self):
#         pass
    
# class Swimmer:   # fixed typo (Swimmmer → Swimmer)
#     def swim(self):
#         pass
    
# class FlyingFish(Flyer, Swimmer):   # added missing colon
#     pass


        #READING DATA
# class InvalidOperationError(Exception):
#     pass


# class Stream:
#     def __init__(self):
#         self.opened = False
        
#     def open(self):
#         if self.opened:
#             raise InvalidOperationError("Stream is already open.")
#         self.opened = True
        
        
#     def close(self):
#         if not self.opened:
#             raise InvalidOperationError("Stream is already closed.")
#         self.opened = False
        

# class FileStream(Stream):
#     def read(self):
#         print("Reading data from a file")

# class NetworkStream(Stream):
#     def read(self):
#         print("Reading data from a network")


            #ABSTRACT BASE CLASSES
# from abc import ABC, abstractmethod            
            
# class InvalidOperationError(Exception):
#     pass


# class Stream(ABC):
#     def __init__(self):
#         self.opened = False
        
#     def open(self):
#         if self.opened:
#             raise InvalidOperationError("Stream is already open.")
#         self.opened = True
        
        
#     def close(self):
#         if not self.opened:
#             raise InvalidOperationError("Stream is already closed.")
#         self.opened = False
        
#     @abstractmethod
#     def read(self):
#         pass

# class FileStream(Stream):
#     def read(self):
#         print("Reading data from a file")

# class NetworkStream(Stream):
    
    
#     def read(self):
        
        
#         print("Reading data from a network")
        
 
# class MemoryStream(Stream):
#     def read(self):
#         print("Reading data from a memory stream.")
       
# stream = MemoryStream()
# stream.open()


            #POLY MORPHISM  = MAN FORM
# from abc import ABC, abstractmethod


# class UIControl(ABC):
#     @abstractmethod
#     def draw(self):
#         pass
    
    
# class TextBox(UIControl):
#     def draw(self):
#         print("TextBox")
        
        
# class DropDownList(UIControl):
#     def draw(self):
#         print("DropDownList")
    
# def draw(controls):
#     for control in controls:
#         control.draw()
        
        
# ddl = DropDownList()
# textbox = TextBox()
# draw([ddl, textbox])



        #DUCK TYPING
# from abc import ABC, abstractmethod
  
# class TextBox:
#     def draw(self):
#         print("TextBox")
        
        
# class DropDownList:
#     def draw(self):
#         print("DropDownList")
    
# def draw(controls):
#     for control in controls:
#         control.draw()



            #EXTENDING BUILT-IN TYPES
# class Text(str):
#     def duplicate(self):
#         return self + self  
    
    
# class TrackableList(list):
#     def append(self, object):
#         print("Append called")
#         super().append(object)
       
        
# list  = TrackableList()
# list.append("1")   



        #DATA CLASSSES
# class Point:
#     def __init__(self, x, y):
#             self.x = x
#             self.y = y
           
           
#     def __eq__(self, other):
#                   return self.x == other.x and self.y == other.y
           
           
# from collections import namedtuple
 
# Point = namedtuple("point", ["x",  "y"])           
# p1 = Point(x=1, y=2)
# p1 = Point(x=10, y=2)
# p2 = Point(x=1, y=2)
# print(p1 == p2)




            #MODULES  
def calc_tax():
    pass


def calc_shipping():
    pass

