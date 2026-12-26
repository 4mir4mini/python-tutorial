horof = input("Enter Your Word: ")

def count_vowels(vorodi):
    tedad = 0
    words = "aeiou"

    for x in vorodi.lower():
        if x in words:
            tedad += 1

    return tedad

print(count_vowels(horof))