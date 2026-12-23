# in this we will learn the basic syntax and the usage of list in python 
goods = ["Pepsi", "Coke", "Fanta", "Sprite", 
         "Goldberg","7up", "Mirinda", 
         "Mountain Dew", "wine"] # initialised a list variable 

print("This are the items in the list:\n", goods) # this will print the whole list

# let's get to know the postion of each element 
item1 = goods[0] # this will get the first element of the list
item2 = goods[1] # this will get the second element of the list 
print()
print(goods[8])

# we can figure an item from the end of a list even without knowing the lenght of the list 
print()
print(goods[-3])# this prints the last element in the list 

item3 = goods[2] # this will get the third element of the list
if item3:
    print("The third element of the list is", item3)
