# simple app greeting the user and saving the input

name = input("What is your name? ")
age = input("How old are you? ")

#creating greeting message
greeting = f"Hello, {name}! You are {age} years old."
print(greeting)

#saving the file
with open("/data/greetings.txt", "a") as file:
    file.write(greeting + "\n")

print("Greeting saved to greetings.txt")
