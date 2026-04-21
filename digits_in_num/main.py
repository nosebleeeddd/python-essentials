# Get how many digits a number
# has in python.
# WITHOUT TYPE CASTING

import math

number = 123123131312123

# log10  ,times divided by 10 to reach 1, cant use 0. ---
print(len(str(number)))

if number > 0:
    print(int(math.log10(number)) + 1)
elif number < 0:
    print(int(math.log10(-number)) + 1)
else:
    print(1)

#--------------------------------------


# COUNTER -----------------------------------
print(len(str(number)))

counter = 1
while abs(number) >= (10 ** counter):
    counter += 1
print(counter)

# -------------------------------------


# TYPECASTED ------------------------------------
digit_amount = len(str(number))

#-------------------------------------------
