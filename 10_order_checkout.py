# Calculate an order total with discount and shipping

tedad_kala = int(input('Tedad Kala Ra Vared Konid : '))

list_kala = []
for x in range(1, tedad_kala + 1):
    kala = int(input(f"Qeymat Kalaye {x} : "))
    list_kala.append(kala)

mablagh_kol = 0
for mabalagh in list_kala:
    mablagh_kol += mabalagh

def calculate_discount(mablagh):
    if mablagh >= 500:
        return mablagh * 15 / 100
    elif mablagh >= 200:
        return mablagh * 10 / 100
    elif mablagh < 200:
        return 0

def calculate_shipping(meghdar):
    if meghdar >= 300:
        return 0
    else:
        return 25

takhfif = calculate_discount(mablagh_kol)
mablagh_akhar = mablagh_kol - takhfif
hazine_ersal = calculate_shipping(mablagh_akhar)

print(f'Mablagh Kol : {mablagh_kol}')
print(f'Meghdar Takhfif : {takhfif}')
print(f'Shipping : {hazine_ersal}')
print(f'Mablagh Akhar {mablagh_akhar + hazine_ersal}')