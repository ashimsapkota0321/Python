name = input("Enter your name: ")
messgae = input("Enter a message: ")

content = f"Name: {name}\nMessage: {messgae}"

with open('details.txt','w') as f:
    f.write(content)

with open('details.txt','r') as f:
    data = f.readlines()
    print(f"Data from txt file: \n{data}")