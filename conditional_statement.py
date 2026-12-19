# write a program to decided if a candidate can vote
name_of_candidate = input("What's your name?: ").upper()
age_of_candidate = int(input("How old are you?: "))

two_years_to_come = 2 #this will be added to the age incase the candidate is not upto 18 yet. 
print("\n-------------    --------------\n")
print("Welcome to the voting platorm " + name_of_candidate )
# let's check if candidate can vote
if age_of_candidate >= 18:
    print(name_of_candidate , "You are eligilbe to vote")
    print("You are ", age_of_candidate , "Years old")
# this will check if the candidate will be upto 18 years in two years to come 
elif (age_of_candidate + two_years_to_come) >= 18:
    print(name_of_candidate , "You are eligilbe to vote")
    print("You are ", age_of_candidate , "Years old")
    print("in two years to come, you will be upto voting age")
# the final condition when every condition is not met 
else:
    print(name_of_candidate , "You are NOT eligilbe to vote")
    print("You are ", age_of_candidate , "Years old")