# Assignment num 1
full_name = "Blessing Onyema"          
first_name = full_name.split()[0]
shift = len(first_name)

# Encrypt
encrypted = ""
for ch in full_name:
    if ch.isalpha():
        base = ord('A') if ch.isupper() else ord('a')
        encrypted += chr((ord(ch) - base + shift) % 26 + base)
    else:
        encrypted += ch

# Decrypt
decrypted = ""
for ch in encrypted:
    if ch.isalpha():
        base = ord('A') if ch.isupper() else ord('a')
        decrypted += chr((ord(ch) - base - shift) % 26 + base)
    else:
        decrypted += ch

print("Exercise 1")
print(f"Original : {full_name}")
print(f"Encrypted: {encrypted}")
print(f"Decrypted: {decrypted}\n")

#Assignment num 9

# Each friend's list of 8 movies
you = {"Inception", "Mad Max", "Parasite", "Gladiator", "The Matrix", "Interstellar", "Joker", "Titanic"}
friend1 = {"Inception", "Parasite", "Joker", "Avatar", "Top Gun", "Gladiator", "The Godfather", "Pulp Fiction"}
friend2 = {"Inception", "Mad Max", "Gladiator", "Pulp Fiction", "Interstellar", "Fight Club", "Joker", "Forrest Gump"}

# All three agree
all_three = you & friend1 & friend2

# Only you want
only_you = you - (friend1 | friend2)

# Movies only two want
only_two = {}
pairs = [("You & Friend1", you & friend1 - friend2),
         ("You & Friend2", you & friend2 - friend1),
         ("Friend1 & Friend2", friend1 & friend2 - you)]

for label, movies in pairs:
    if movies:
        only_two[label] = movies

# Best compromise pick, movie with highest agreement count
agreement_count = {}
for movie in you | friend1 | friend2:
    count = (movie in you) + (movie in friend1) + (movie in friend2)
    agreement_count[movie] = count

best_compromise = max(agreement_count, key=agreement_count.get)
best_score = agreement_count[best_compromise]

print("Movies all three agree on:", all_three)
print("Movies only you want:", only_you)
print("Movies only two people want:")
for label, movies in only_two.items():
    print(f"  {label}: {movies}")
print(f"Best compromise pick: '{best_compromise}' (agreed by {best_score} people)")
