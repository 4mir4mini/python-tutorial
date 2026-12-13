print('Be Calculator Khosh Omadid !')
number_1 = int(input('Number Aval Ro Vared Konid: '))
number_2 = int(input('Number Dovom Ro Vared Konid: '))
amalgar = input('Amal Gar Ra Vared Konid (zarb, taqsim, jam, menha): ').lower()

def calculator(num1, num2, amal):
    if amal == 'zarb':
        return num1 * num2
    elif amal == 'taqsim':
        return num1 / num2
    elif amal == 'jam':
        return num1 + num2
    elif amal == 'menha':
        return num1 - num2
    else:
        print('amal gar dar list nist !')

result = calculator(number_1, number_2, amalgar)

if amalgar == 'zarb':
    amalgar = "*"
elif amalgar == 'taqsim':
    amalgar = "/"
elif amalgar == 'jam':
    amalgar = "+"
elif amalgar == 'menha':
    amalgar = "-"

print(f"{number_1} {amalgar} {number_2} = {result}")
