# OPERATIONs IN LIST COMPREHENSION

# THIS WORKS BUT ITS FASTER TO USE RANGE---
#numbers = [1,2,3,4,5,6,7]

#powers_of_two = [2 ** x for x in numbers]

#print(powers_of_two)
#------------------------------------------




# RANGE METHOD-----------------------------

#powers_of_two = [2 ** x for x in range(20)]

#print(powers_of_two)
#------------------------------------------




# RANGE WITH IF CONDITION--------------------------------

powers_of_two = [2 ** x for x in range(25) if x % 5 == 0]

print(powers_of_two)
# gets only nums divisible by 5--------------------------
