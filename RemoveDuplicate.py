number_list = [1,2,2,3,4,4,5,6,6,5,7,8]

unique_number = []
print()

#Using Loop
print("Using Loop")
for num in number_list:
    if num in unique_number:
        pass
    else:
        unique_number.append(num)

print("Input:",number_list)
print("Output:",unique_number)
print()
print("Using Set")

#Using set
number_list2 = list(set(number_list))
print("Input:",number_list)
print("Output using set:",number_list2)
print()