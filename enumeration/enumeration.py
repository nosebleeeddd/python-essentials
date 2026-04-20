# Enumeration
# useful for indexing data
# takes collection and assigns
# index to all values
mynames = ['Jon', 'Mike', 'Anna', 'Bob', 'Sara']

# NO ENUMERATE EXAMPLE-------------------

counter = 0
for name in mynames:
    print(f'{counter}: {name}')
    counter += 1
#----------------------------------------

# ENUMERATE EXAMPLE

# takes collection and assigns an index to all values
for index, name in enumerate(mynames):
    print('f{index}: {name}')

print(enumerate(mynames))
