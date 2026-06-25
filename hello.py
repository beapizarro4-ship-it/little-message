print("hello world")
print ("my name is Bea")

# string
learner = 'Terra Firma'
print(learner)

# integer
_ideal_pet_number = 3
print (_ideal_pet_number)

# float / decimal
banana_cost = 2.99
print(banana_cost)

# Boolean true/false
vaccination_status = True
print(vaccination_status)

# modulo
print(10/3)
print(10%3)

# exponent
print(2**5)

#  find the area of a rectangle
# length = input("what is the length?")
# ^creates a string format for the pop-up prompt
length = int(input("what is the length?"))
# creates an integer format for the prompt
length = 20
width = 20

area = length * width

print(area)

# find the tax amount
price = 10
tax = price * 0.08
print(tax)

# find the average
avg = (10+10+10)/3
print(avg)

# ask the user their favorite color
fav_color=input('what is your favorite color?')

print(fav_color)
print(f"Your favorite color is {fav_color}")
# ^ the f assigns a function to the {variable}

# this is a comment to test multiple inputs
print("this", "is", "what", "it", "is")

# create a receipt
# introduce values at the top of the script to make a schema dynamic and to avoid inputting hard values
customerName = input('Enter customer Name: ')
itemPrice = float(input("What's the item price?"))

customerName = "Colton"
itemPrice = 7.95
quantity = 42
totalCost = itemPrice*quantity
roundedCost = round(totalCost,2)

# customer Name
print(f"Customer: {customerName}")

# price of purchase
print(f'Item Price: ${itemPrice}')

# quantity of products purchased
print(f"Quantity: {quantity}")

# total cost
print(totalCost)
print("I'm a silly goose")
