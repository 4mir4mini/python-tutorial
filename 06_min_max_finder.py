# Find the smallest and largest numbers in a list

numbers = [12, -4, 27, 0, 9, -11]
largest = numbers[0]
smallest = numbers[0]


for num in numbers:
    if largest < num:
        largest = num

    if smallest > num:
        smallest = num

print(f'Largest: {largest}\nSmallest: {smallest}')