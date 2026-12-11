# Analyze a number and determine its properties.

num1 = input('Yek Adad Vared Konid : ')
vorodi = int(num1)

if vorodi > 0: 
    print('Adad Positive Ast')
elif vorodi < 0:
    print("Adad Negetive Ast")
else:
    print("Adad 0 Ast")

if vorodi % 2 == 0:
    print("Adad Zoj Ast")
else:
    print("Adad Fard Ast")

if vorodi % 3 == 0:
    print("Adad Be 3 Baksh Pazir Ast")
else:
    print("Adad Be 3 Baksh Pazir Nist")


print(f"Square: {vorodi ** 2}")