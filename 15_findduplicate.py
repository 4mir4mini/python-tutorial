numbers = [5, 2, 8, 5, 3, 2, 5, 9]

def find_duplicates(vorodi):
    final = []
    duplicates = []

    for x in vorodi:
        if x in duplicates:
            if x not in final:
                final.append(x)
        else:
            duplicates.append(x)

    return final


print(find_duplicates(numbers))