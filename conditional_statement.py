# write a program to decided if a candidate can vote
name_of_candidate = input("What's your name?: ").upper()
age_of_candidate = int(input("How old are you?: "))

print("\n-------------    --------------\n")
print("Welcome to the voting platorm " + name_of_candidate )
# let's check if candidate can vote
if age_of_candidate >= 18:
    print(name_of_candidate , "You are eligilbe to vote")
    print("You are ", age_of_candidate , "Years old")
