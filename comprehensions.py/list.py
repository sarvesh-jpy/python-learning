menu = [
    "masala",
    "butter chicken",
    "paneer tikka",
    "chole bhature",
    "biryani",
    
]

masala_dishes = [fuck for fuck in menu if  len(fuck) > 5]

print(masala_dishes)

# BAD: Nobody knows what this does at a glance
matrix = [(1, 2, 3), (4, 5, 6), (7, 8, 9)]
flat = [num for row in matrix for num in row if num % 2 == 0]
print(flat)