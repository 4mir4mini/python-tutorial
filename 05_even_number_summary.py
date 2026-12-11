# Count and sum the even numbers in a list.

numbers = [3, 8, 11, 14, 20, 7]
even = 0
evensum = 0

for num in numbers:
    if num % 2 == 0:
        even += 1
        evensum += num

print(f'Even Count : {even} \nEven Sum : {evensum}')