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