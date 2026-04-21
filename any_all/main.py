# any() and all() function with list
# comprehensions and lambda

# any() returns true if any element in a collection returns true
# all() returns true only if all elements in a collection returns true


numbers = [11, 12, 54, 33, 24, 34]

# filter using lambda
even = lambda x: x % 2 == 0

# for every number in numbers we want evens
result = [even(number) for number in numbers]

# if any number is even, else
if any(result):
    print("At least one number is even")
else:
    print("No number is even")

# if all elements are even print
if all(result):
    print("all numbers are even!")


