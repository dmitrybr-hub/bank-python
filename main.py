name = input("Enter your name: ")
age = int(input("Enter your age: "))

if age >= 18 and age < 21:
    print(f"{name}, you are an adult, but not responsible for others.")
elif age >= 21:
    print(f"{name}, you are responsible for other people.")  
else: 
    print(f"{name}, you are a minor.")



