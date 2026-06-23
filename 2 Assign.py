#  Exercise 3
student_data = [
    ("Amaka", [78, 65, 90, 82]),
    ("Issy",    [55, 60, 58, 62]),
    ("Jou",     [40, 35, 50, 45]),
    ("Rex",  [88, 91, 85, 95]),
    ("Clare",    [60, 60, 60, 60]),
    ("Mimi",    [70, 72, 68, 74]),
    ("Ebby",    [48, 50, 44, 46]),
]
def calculate_average(scores_list):
    return sum(scores_list)/len(scores_list)

def sort(any_list):
    n = len(any_list)
    for i in range(n - 1):
        max_index = i
        for j in range(i + 1, n):
            if any_list[j] > any_list[max_index]:
                max_index = j
        any_list[i], any_list[max_index] = any_list[max_index], any_list[i]
    return any_list

def get_grade(average):
    if average >= 70:
        return "A, Excellent!"
    elif average >= 60 and average <= 69:
        return "B, Very Good!" 
    elif average >= 50 and average <= 59:
        return "C, Good"
    elif average >= 40 and average <= 45:
        return "D, Pass"
    else:
        return "F, Fail"

def rank_students(student_data):
    average_list = []
    dict_name_score ={}
    for data in student_data:
        dict_name_score[calculate_average(data[1])]= data[0]
        average = calculate_average(data[1])
        average_list.append(average)
    print(dict_name_score)
    sorted_average_list = sort(average_list)
    for average in average_list:
        my_index =  sorted_average_list.index(average)
        position = my_index + 1
        print(f"{position:<6}{dict_name_score[average]:<14}{average:>8.2f}  {get_grade(average):^7}")
        

rank_students(student_data)



#Exercise 6
"""
Exercise 6 — Multiplication Table & Pattern Generator
Topics: Functions · Nested Loops · If statements

Write a function `print_pattern_table(n)` that:
- Prints multiplication tables from 1 to n.
- Uses nested loops.
- Highlights (with *) all multiples of 3, 5, and 7 using if conditions.
- Also prints a visual pattern (e.g., triangle or square) based on n.

In main code, generate patterns for n = 10 and n = 15.
"""

print("""WELCOME TO THE MULTIPLICATION TABLE AND PATTERN GENERATOR""")
def triangle(n):
    for i in range(1, n+1):
        print("*" * i)

def square(n):
    for i in range(1, n+1):
        print("*" * n)



def print_pattern_table(n):
    for i in range(1,n+1):
        for j in range(1, n+1):
            product = i*j
            if product % 3 == 0 or product % 5 == 0 or product % 7 == 0:
                print(f"*{i} * {j} = {i*j}*")
            else:
                print(f"{i} * {j} = {product}")
    square(n)
    triangle(n)

print_pattern_table(10)
print_pattern_table(15)