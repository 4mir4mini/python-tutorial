numbers = [12, 5, 20, 8, 20, 15, 12]

def second_largest(vorodi):
    if len(vorodi) < 2:
        return None

    largest = vorodi[0]
    second = vorodi[0]
    found_second = False

    for x in vorodi[1:]:
        if x > largest:
            second = largest
            largest = x
            found_second = True
        elif x < largest:
            if not found_second or x > second:
                second = x
                found_second = True

    if found_second:
        return second
    return None

print(second_largest(numbers))
print(second_largest([7, 7, 7]))