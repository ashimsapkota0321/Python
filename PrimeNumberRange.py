
num1 = int(input("Enter start number: "))
num2 = int(input("Enter end number: "))

prime_number_list = []

for i in range(num1,num2+1):
    for j in range(2,int(i**0.5)+1):
        if i%j == 0:
            break
    else:
        prime_number_list.append(i)

print(prime_number_list)