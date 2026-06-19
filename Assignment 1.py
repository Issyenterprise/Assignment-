# Assignment num 6

# All students (at least 10 names)
all_students = {"Issy", "Bob", "Charlie", "Diana", "Eve", "Esther", "Grace", "Henry", "Ivy", "Jack"}

# Attendance per day
monday = {"Issy", "Bob", "Charlie", "Diana", "Grace", "Henry"}
tuesday = {"Bob", "Charlie", "Eve", "Esther", "Grace", "Ivy", "Jack"}
wednesday = {"Issy", "Charlie", "Diana", "Eve", "Esther", "Grace", "Henry"}

attended_all = monday & tuesday & wednesday
missed_at_least_one = all_students - attended_all
only_once = (monday ^ tuesday ^ wednesday) - (monday & tuesday) - (tuesday & wednesday) - (monday & wednesday)
never_attended = all_students - (monday | tuesday | wednesday)

print("Attended all 3 days:", attended_all)
print("Missed at least one day:", missed_at_least_one)
print("Attended exactly once:", only_once)
print("Never attended:", never_attended)



#Assignment num 8
full_name = "Onyemachi Joe"
mother_name = "Okoro Adaku"
street = "Chukwu Avenue"

combined = (full_name + mother_name + street).replace(" ", "").lower()
char_count = len(combined)
unique_letters = set(combined)

vowels = set("aeiou")
vowel_count = sum(1 for ch in combined if ch in vowels)
vowel_percentage = (vowel_count / char_count) * 100

# Most repeated letter
from collections import Counter
if combined:
    most_common = Counter(combined).most_common(1)[0][0]
else:
    most_common = None

has_all_vowels = vowels.issubset(unique_letters)

print(f"Total characters (no spaces): {char_count}")
print(f"Unique letters: {unique_letters}")
print(f"Vowel percentage: {vowel_percentage:.1f}%")
print(f"Most repeated letter: {most_common}")
print(f"Contains all 5 vowels: {has_all_vowels}")