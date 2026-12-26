# in this we will learn the basic syntax and the usage of list in python 
goods = ["Pepsi", "Coke", "Fanta", "Sprite", 
         "Goldberg","7up", "Mirinda", 
         "Mountain Dew", "wine"] # initialised a list variable 

print("This are the items in the list:\n", goods) # this will print the whole list
new_goods = goods[5]= "33" # this will change the value of the 5th index in the list
print("\n", goods)
print(new_goods)

# Add  new item to the list 
goods.append("Red Bull") # this will add a new item to the list
print("\n", goods)
print("\n", goods[-1])

new_stock = goods
print(new_stock)
new_stock[1]= "American Cola"
print(new_stock)

new_stock = goods
print(new_stock)
new_stock[6] = "Bigi tropical"
print(new_stock)

# Inserting element
new_stock.insert(4, "Trophy")
print(new_stock)

# applying different types of item removal
del new_stock[6] # del an item by the number of its index
print( new_stock)
new_stock.remove("Goldberg") # removes an item by its name

print(new_stock)
# using pop()
deleted_value = new_stock.pop() # removes items from the last index of the list 
print(deleted_value)
print(new_stock)
new_stock.pop(-2)
print(new_stock)