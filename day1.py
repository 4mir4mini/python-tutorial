# This is a simple program that takes the user's name and age as input, adds 5 to the age, and then prints out a message with the user's name and their age in 5 years.

name = input('name khod ra vared konid : ')
age = input('sen khod ra vared konid : ')
newAge = int(age) + 5

print(f'Esm Shoma {name} Va Sen 5 Sal Bad Shoma {newAge}')

# Calculate the sum and average of two numbers, then compare them.

num1 = int(input('Adad Aval ra vared konid : '))
num2 = int(input('Adad Dovom ra vared konid : '))

numList = [num1, num2]
total = 0

for num in numList:
    total += num

avarage = total / len(numList)

if numList[0] > numList[1]:
    print('Adad Aval Bozorg Tar Bod')
elif numList[0] < numList[1]:
    print('Adad Dovom Bozorg Tar Bod')
else:
    print('Jof Adad Barabar Bodan')

print('Sum:', total)
print('Average:', avarage)