print("welcome to the interactive personal data collector!\n")

name=input("please enter your name:")
age=int(input("please enter your age:"))
height=float(input("please enter your height in meters:"))
fav_number=int(input("please enter your favourite number:"))
print()

print("THANK YOU", end="!")
print("HERE IS THE INFORMATION WE COLLECTED:")

print(f"name: {name} (type:{type(name)}, memory address:{id(name)})")
print(f"age: {age} (type:{type(age)}, memory address:{id(age)})")
print(f"height: {height} {type(height)},memory addeess:{id(height)})")
print(f"favourite number:{fav_number}{type(fav_number)},memory address:{id(fav_number)})")

print("your birth year is approximately:2003 based on your age of 22")
print()
 
print("Thank you for using the personal data collector. Goodbye!")

