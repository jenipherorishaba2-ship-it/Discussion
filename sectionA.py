# Write a Python function named "circle_area" that takes the radius of a circle as a parameter and returns the area of the circle. Use the formula: area = π * r^2.
#(Assume π ≈ 3.14). Test the function with a radius of 4. (5 marks) 

def circle_area (radius):
 pi = 3.14
 area = pi*radius** 2
print(circle_area(4))

#create a function that calculates the area of a triangle. the function must take in two parameters,(base and height).

def triangle_area(base,height):
  area = 0.5*base*height
  return area
result = triangle_area(2,4)
print(f"the area of the triangle is {result:.4f}")
#the 4f is for formatting the decimal places 4dps

print(f"the area of the triangle is {result:.0f}")
#we get odps

 
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

sum_result = num1 + num2
quotient = num1 / num2
product = num1 * num2
difference = num1 - num2

print(sum_result, "sum")
print(product, "product")
print(quotient, "quotient")
print(difference, "difference")

#create two variables ,assign them values 
def calculations(num1,num2):
 sum = num1 + num2
 difference = num1 - num2
 product = num1 * num2
 quotient = num1 / num2
 return sum,difference,product,quotient


 num1 = 6
 num2 = 8
result2 = calculations(num1,num2)

sum_result,difference_result,quotient_result,product_result = calculations(4,6)
print(f"sum of {num1} and {num2} is sum_result, difference of  {num1} and {num2} is difference_result, product of  {num1} and {num2} is product_result,quotient of  {num1} and {num2} is quotient_result ")

# a) Define obect-Oriented Programming (OOP) and explain its significance in software development. (3 marks)

#object oriented program is a way of designing a programs around around objects and classes, focusing on reusability and modularity.
 
 #its significance
#it ensures faster development; re use code, save time
#it is also easy to mantain ; it fixes bugs without breaking everything.

# b) What is a class in OOP? How does it differ from an object? (2 marks)

# aclass is a blueprint or a template used to create objects while an object is a real usable entity created from blueprint.

# 4(ii) Write a program that counts the occurrences of each word in a given sentence. Example:
# for the sentence "python exam ," the output should be {'python': 1, 'exam': 1}. (5 marks)

#function to return the sum of two numbers
# Define the function
def add_numbers(a, b):
    return a + b

# Test the function
result = add_numbers(3, 4)
print("The sum of 3 and 4 is:", result)



#Write a Python function that takes two parameters (a and b) and returns their sum.
# Test the function with values a=3 and b=4. (5 marks)

# Function that takes two parameters and returns their sum
def add_numbers(a, b):
    return a + b

# Test the function with a = 3 and b = 4
result = add_numbers(3, 4)

# Print the result
print("The sum is:", result)


# 4(iv) Create a class called Car with attributes brand ,name and color. Instantiate an object of the
# Car class and print its attributes.. (5 marks)

# Create a class called Car
class Car:
    def __init__(self, brand, name, color):
        self.brand = brand
        self.name = name
        self.color = color

# Instantiate an object of the Car class
#to istatiate means to create an object from a class
my_car = Car("Toyota", "Corolla", "Red")

# Print its attributes
print("Brand:", my_car.brand)
print("Name:", my_car.name)
print("Color:", my_car.color)


# 4(v) Add a method called start_engine to the Car class that prints a message saying the engine
# of the car has started. Create an instance of Car and call the method. (5 marks)

# Create the Car class
class Car:
    def __init__(self, brand, name, color):
        self.brand = brand
        self.name = name
        self.color = color

    # Add the start_engine method
    def start_engine(self):
        print("The engine of the car has started.")

# Create an instance of Car
my_car = Car("Toyota", "Corolla", "Red")

# Call the method
my_car.start_engine()












