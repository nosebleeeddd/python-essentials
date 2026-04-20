# List comprehensions

# INSTEAD OF THIS----------------------------------
#numbers = [18, 16, 22, 66, 23, 15, 54]

#new_list = []

#for number in numbers:
#    if number % 2 == 0:
#        new_list.append(number)

#print(new_list)

# WE USE LIST COMPREHENSIONS FOR EFFICIENCY-------

# SAME BUT A LIST COMPREHENSION
numbers = [18, 16, 22, 66, 23, 15, 54]

new_list = [x for x in numbers if x % 2 == 0]

print(new_list)

