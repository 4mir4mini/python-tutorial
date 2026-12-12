# Analyze and slice a username.

username = input('Username Jahat Analyze Benevisid: ')

def check_length(length):

    if length > 12:
        return "Kheyli Boland"
    elif length >= 6:
        return "Khobe"
    else:
        return "Kootahe"

print(f"length: {len(username)}\n3 Kalame Aval: {username[0:3]}\n3 Kalame Akhar: {username[-3:]}\nYeki Dar Mian: {username[::2]}\nUsername Bar Aks: {username[::-1]}\nTool Username: {check_length(len(username))}\nBedone avalin va akharin harf: {username[1:-1]}")