# print("Hello World")

# able = "This is a boy" + " This is a girl"
# print(able)


# a = 1
# b = 2
# if a == b:
#     print("This is true")
# else:
#     print("a is not equal to b")


# b = "Yes"
# c = b
# print(c)




#DATA TYPES
# a = "first"
# b = 1
# c = ['apple', 'orange', 'mango']
# d = 1j
# e = 6.5

# print(type(a))
# print(type(b))
# print(type(c))
# print(type(d))
# print(type(e))

#CASTING
# f = str(b)
# print(type(f))

#ACESSING STRINGS NUMBERS/LETTERS
# a = "Hello World";
# print("Yes")
# print(a[4])

# #SLICING
# print(a[6:11])

# b = a[0]
# b = a[0:6]
# print(b)

# c = len(a)
# print(c)

#WHEN INDEXING, WE START COUNT FROM 0 BUT, WHEN PRINTING OUT THE LENGTH WE START COUNT FROM 1


#LIST
# my_list=["wood","orange","chair","apple"]

#Acessing List
# print(my_list[2])

#Accessing List Item From Behind
# print(my_list[-1])

#Changing Item In A List
# my_list[1]="table"
# print(my_list)

#FOR LOOP
# for x in my_list:
#     print(x)
    
# if "chord" in my_list:
#     print("Yes")

#CHECKING FOR LENGTH OF A LIST
# a= len(my_list)
# print(a)


#ADDING TO A LIST
# a= my_list.append("box")
# print(my_list)

#INSERT ALLOWING ADDING BUT WITH A SPECIFIC PLACE YOU WANTS TO PUT IT.
# a= my_list.insert(2,"man")
# print(my_list)

#Removing from a List
# a = my_list.remove("chair")
# print(my_list)

# my_2_list = ["grass", "machine", "car"]

# b = my_list + my_2_list
# print(b)


#DICTIONARY
# my_dict =  {
#         "name": "Sam",
#         "age":32,
#         "gender": "male"
# }

# c = my_dict["age"]
# print(c)

# my_dict["age"] = 40
# print(my_dict)

# for y in my_dict:
#     print(y)
    
#     if "age" in my_dict:
#         print('Yes')
        
#     if "pawpaw" in my_dict:
#         print('Yes')
        
#         d = len(my_dict)
#         print(d)
        
# my_dict["occupation"] = "Python Developer"

# for y in my_dict:
#     print(my_dict)
    
    
# del my_dict["gender"]  # Deletes the 'age' key

# print(my_dict)
        
        
        #If Statement

# a=5
# b=5
# if a>b:
#     print("b is greater than a")
#     a==b*5
# elif b==5:
#     print("b is equal to 5")
# else:
#     print("b is less than a")
    
# if b>a:
#     print("b is greater than a")

#WHILE LOOP

# b = 10
# while b < 21:
#     if b==18:
#         break
#     print(b)
#     b= b+1


#FOR LOOP

# b = ["Hello", "world"]

# for each_word in b:
#     print(each_word)

    
# b = ["Fruit", "Furniture"]
# c = ["Apple", "Chair"]

# for each_word in b:
#     print(each_word)
# for each_fruit in c:
#     print(each_fruit)

#PYTHON FUNCTION
 
# def addition():
#     a=10
#     b=15
    
#     c=a+b
#     return c
    
# print(addition())
#//
# d = addition()
# print

#OR
# def addition(a,b):
#     c=a+b
#     return c


# print(addition(10,12))

#OR
# def addition(a,b=6):
#     c=a+b
#     return c

# print(addition(10,2))


#CLASS AND OBJECT ORIENTED PROGRAMMING
   
   #Class name start with upper case while function starts with lower case    
        
class Dog():
    def __init__(self, breed, size):
        self.breed = breed
        self.size = size
        print("The dog's breed is {}".format(self.breed))
    
    def eat(self, food):
        print("The {} dog breed loves {}".format(self.breed, food))
    
    def sleepTime(self, time):
        print("The dog breed, which loves {}, sleeps at {}".format(self.breed, time))

dog = Dog("maltese", "Medium")
dog.eat("Dog Food")
dog.sleepTime("10:00 P.M")