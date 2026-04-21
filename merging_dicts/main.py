# Merging Dictionaries
#

dict1 = {'a': 1, 'b': 7}
dict2 = {'b': 4, 'c': 8}


# MODERN METHOD,merging operator python3.9 ----------------
dict3 = dict1 | dict2
dict4 = dict1 |= dict2

#----------------------------------------------------------

# ANY PYTHON VERSION --------------------------------------
# cycles between dictionaries
dict3 = dict(dict1.items() | dict2.items())
print(dict3)

#----------------------------------------------------------


# IN VARIABLE ---------------------------------------------


# creating new dict with all of dict items
dict3 = {**dict1, **dict2}                          # replaces d1 with d2 vars

print(dict3)

#----------------------------------------------------------



# UPDATE , combines and replaces existing values with dict2
dict1.update(dict2)
print(dict1)

#-----------------------------------------------------------
