name = "Dmitry"
print(len(name))

for letter in name:
    print(letter)

names = ["Dmitry", "Gabriel"]

for name in names:
    print(name)

for i in range(len(names)):
    print(names[i])

grade = [5, 8.5, 3, 10, 1]

for i in grade:
    if i >= 7:
        print("approved")
    elif i >= 5:
        print("Recovery")
    else:
        print("Failed")
