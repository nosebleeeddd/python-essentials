# zip function
# Creates a collection of tuples
# with passed values.


names = ['Anna', 'John', 'Bob', 'Mike', 'Jim']
ages = [17, 22, 25, 35, 65, 12]




# iterate over tuple name and age
# ZIP METHOD -------------------------------------------
for name, age in zip(names,ages):
    print(f"Name: {name}, Age: {age}")

# ------------------------------------------------------


# DICTIONARIES ---------------------------------------
letters = ['b', 'a', 'c', 'e']
numbers = [3, 2, 4, 1]

mydict = dict(zip(letters, numbers))
print(mydict)

#-----------------------------------------------------


# PRACTICAL EXAMPLE-------------------------------------
sales = [500, 200, 600, 1200, 500]
costs = [200, 600, 500, 100, 700]

for sale, cost in zip(sales, costs):
    print(sale-cost)

#-------------------------------------------------------


# PRACTICAL EXAMPLE 2-----------------------------------
# sort by letters or the first parameter passed to zip
letters = ['b', 'a', 'c', 'e']
numbers = [3, 2, 4, 1]

data = sorted(zip(letters, numbers))
print(data)

# seperate collections
letters, numbers = zip(*data)
print(letters)
print(numbers)

# ------------------------------------------------------


# UNZIP -------------------------------------------------
# unzips to a tuple and can be type-casted to list
zipped = [('Mike', 50),('Bob', 20), ('Anna', 70), ('John', 45)]

names, ages = zip(*zipped)

print(names)
print(list(ages))


#--------------------------------------------------------


# NO ZIP METHOD -----------------------------------------

for i in range(len(names)):
    print(f"Name: {names[i]}, Age: {ages[i]}")

# -------------------------------------------------------
