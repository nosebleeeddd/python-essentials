# Map function

# pass a function and a collection
# u want to apply the function to.
# good for readibility


numbers = [13, 8, 12, 2, 5, 90, 23]

# sqaure function
def square(x):
    return x * x

new_list = []

# iterate thru numbers
for i in numbers:
    new_list.append(square(i))


# map square function on collection of numbers
new_list = map(square, numbers)
print(list(new_list))




