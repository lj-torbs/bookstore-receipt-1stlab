# Task 2: Strings (15 points)
#
# The first five lines read the input for you. Do not change them.
# Then print exactly four lines. Example, if the input is:
#     "  juan "          (first name)
#     " DELA CRUZ"       (last name)
#     " intro to python " (book title)
#     2                  (quantity)
#     BK-2024-1234       (reference code)
# the program prints:
#     Student: Dela Cruz, Juan
#     Username: jdela cruz
#     Book: Intro To Python x2
#     Ref: BK*******234
#
# (A last name with a space is fine: the username keeps the space.)
#
# Rules:
#   Student  = last name, then a comma and a space, then first name (both in Title Case)
#   Username = first letter of the first name + the whole last name, all lowercase
#   Book     = the title in Title Case, then " x" and the quantity
#   Ref      = first 2 characters, then one "*" for every hidden character, then the last 3
#
# Hints: strip(), title(), lower(), indexing like name[0], slicing like text[:2] and
#        text[-3:], len(), "*" * 5, and f-strings.
#
# RULE: never put text inside input(). The grader types the answers for you.

first_name = input()
last_name = input()
book = input()
qty = input()
ref_code = input()

student = last_name.strip().title() + ", " + first_name.strip().title()
username = first_name.strip()[0].lower() + last_name.strip().lower()
book_output = book.strip().title() + " x" + qty
reference = ref_code[:2] + "*" * (len(ref_code) - 5) + ref_code[-3:]

print("Student:", student)
print("Username:", username)
print("Book:", book_output)
print("Ref:", reference)