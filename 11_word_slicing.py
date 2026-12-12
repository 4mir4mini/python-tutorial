# Slice a word and display its parts.

word = input('Yek Kalame Vared Konid : ')

print(f"{len(word)}\n{word[0:3]}\n{word[-3:]}\n{word[1:-1]}")

print(f'{word[0::2]}\n{word[1::2]}\n{word[::-1]}\n{word[::-2]}')

numbers = [10, 20, 30, 40, 50, 60]

print(numbers[:3])
print(numbers[-3:])
print(numbers[1:5:2])
print(numbers[::-1])