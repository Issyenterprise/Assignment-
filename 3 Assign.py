#Exercise 1
def encrypt_name(full_name, key):
    result = ""
    for char in full_name:
        if char.isalpha():
            if char.isupper():
                new_char = chr((ord(char) - ord('A') + key) % 26 + ord('A'))
            else:
                new_char = chr((ord(char) - ord('a') + key) % 26 + ord('a'))
            result += new_char
        else:
            result += char  # keep spaces and punctuation
    
    if key % 2 == 0:           # if key is even, reverse the whole string
        result = result[::-1]
    return result


def decrypt_name(encrypted_text, key):
    text = encrypted_text
    if key % 2 == 0:           # reverse first if key was even
        text = text[::-1]
    
    result = ""
    for char in text:
        if char.isalpha():
            if char.isupper():
                new_char = chr((ord(char) - ord('A') - key) % 26 + ord('A'))
            else:
                new_char = chr((ord(char) - ord('a') - key) % 26 + ord('a'))
            result += new_char
        else:
            result += char
    return result


# ================== MAIN PROGRAM ==================
full_name = "Nwazuoke Israel"
key = len("Israel")          # key = length of first name = 5 (odd)

encrypted = encrypt_name(full_name, key)
decrypted = decrypt_name(encrypted, key)

print("Original :", full_name)
print("Encrypted:", encrypted)
print("Decrypted:", decrypted)
print("Full cycle successful!", full_name == decrypted)




#Exercise 2
def analyze_age(dob_tuple):
    day, month, year = dob_tuple
    # Hardcoded today's date (22 June 2026)
    today_day, today_month, today_year = 22, 6, 2026
    
    years = today_year - year
    months = today_month - month
    days = today_day - day
    
    if days < 0:
        months -= 1
        days += 30
    if months < 0:
        years -= 1
        months += 12
    
    # Life stage
    if years < 13:
        stage = "Child"
    elif years < 20:
        stage = "Teen"
    elif years < 30:
        stage = "Young Adult"
    elif years < 60:
        stage = "Adult"
    else:
        stage = "Senior"
    
    report = f"Age: {years} years, {months} months, {days} days\nLife Stage: {stage}"
    return report


def compare_ages(person_list):
    oldest = person_list[0]
    youngest = person_list[0]
    
    for person in person_list:
        name, dob = person
        # Compare by year first, then month, then day (simple way)
        if dob[2] < oldest[1][2] or (dob[2] == oldest[1][2] and dob[1] < oldest[1][1]) or \
           (dob[2] == oldest[1][2] and dob[1] == oldest[1][1] and dob[0] < oldest[1][0]):
            oldest = person
        if dob[2] > youngest[1][2] or (dob[2] == youngest[1][2] and dob[1] > youngest[1][1]) or \
           (dob[2] == youngest[1][2] and dob[1] == youngest[1][1] and dob[0] > youngest[1][0]):
            youngest = person
    
    return oldest, youngest


# ================== MAIN PROGRAM ==================
family = [
    ("Alice", (15, 3, 2010)),
    ("Bob", (22, 8, 2005)),
    ("Charlie", (5, 12, 1998)),
    ("Diana", (10, 6, 1965)),
    ("Eve", (30, 1, 2018))
]

print("=== Individual Reports ===")
for name, dob in family:
    print(f"\n{name}:")
    print(analyze_age(dob))

oldest, youngest = compare_ages(family)
print("\n=== Oldest and Youngest ===")
print("Oldest :", oldest[0], "born", oldest[1])
print("Youngest:", youngest[0], "born", youngest[1])