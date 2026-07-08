#Section 1 Assigment 
name = "Mina"
age=30
height= 5.11
is_student= False

print(name, type(name))
print(age, type(age))
print(height, type(height))
print(is_student, type(is_student))

#Section 2 Assignment  
name= input("What's your name?")
birth_year = input("What year were you born?")

birth_year=int(birth_year)
age=2026-birth_year


print(f"Hi, {name}! You are approximately {age} years old.")

#Section 3 Assisgnment 
num_1= input("Enter the first number: ")
num_2= input("Enter the second number: ")

num_1= float(num_1)
num_2= float(num_2)

result= num_1 * num_2

print(f"{num_1} × {num_2} = {result}")

#Section 4 Assignment 
item = "Cup of coffee"
price = 3.50
quantity = 3

total = price * quantity

print("===========================")
print("        RECEIPT")
print("===========================")
print(f"Item:      {item}")
print(f"Price:     ${price}")
print(f"Quantity:  {quantity}")
print("---------------------------")
print(f"Total:     ${total}")
print("===========================")

#Section 5 Assignement

name = input("What's your name? ")
hometown = input("What's your hometown? ")
hobby = input("What's your favorite hobby? ")
fun_fact = input("What's a fun fact about you? ")
birth_year = input("What year were you born? ")

birth_year = int(birth_year)
age = 2026 - birth_year

print("╔══════════════════════════════╗")
print(f"      PROFILE: {name}")
print("╚══════════════════════════════╝")
print(f"Hometown:   {hometown}")
print(f"Hobby:      {hobby}")
print(f"Fun fact:   {fun_fact}")
print(f"Age:        {age}")

