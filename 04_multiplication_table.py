# Display the multiplication table for a number.

print("Be Jadval Zabr Khosh Omadid !")
num1 = input('Adad Ro Vared Konid : ')
vorodi = int(num1)
zarb = range(1, 11)


for x in zarb:
    print(f'{vorodi} * {x} = ', vorodi * x)