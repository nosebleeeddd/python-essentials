# Practical lambda examples


numbers = [8, 66, 12, 13, 45, 66, 88, 44, 34]

# gets only even numbers, typecase list to print interval
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))

print(even_numbers)
