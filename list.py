# in this we will learn the basic syntax and the usage of list in python 
goods = ["Pepsi", "Coke", "Fanta", "Sprite", 
         "Goldberg","7up", "Mirinda", 
         "Mountain Dew", "wine"] # initialised a list variable 
print(goods) # print the list variable

goods.sort() # sorted the list variable
print("\nprint the list  of goods in an order\n", goods) # print the sorted list variable

numbers = [1,45,8,58,98,741,43,102,124,2000]
numbers.sort(reverse=True)

print("\nprint the list of numbers in an order\n", numbers) # print the sorted list variable
# to get the lenght of the list 
print("The length of the goods is: ",len(goods)) # print the length of the list variable
print("The length of the numbers is: ",len(numbers)) # print the length of the list variable

print("The 8th index of the goods list is: ",goods[10-2]) # print the 10th index of the list variable
print(goods[5 : 8])

# it is not compulsory to type 0 indicating the begining of a slicing. by default python knows count starts from 0
print(numbers[:4])

# it is not compulsory to type end number for a list
# python already knows the list will end 
print(goods)
print(goods[5:0])

# creating a list from a list using the slicing 
last_three_goods = goods[-3:]
print(last_three_goods)

# create a list of the first 5 students in a list of a class name 
class_names = ["Ibrahim", "Kenny", "Taiwo", "Peter", "Barakat", "Benson", "Kola", "Josh", "Seun",
               "chibueze"]
first_5_names = class_names[:5]
print(first_5_names)