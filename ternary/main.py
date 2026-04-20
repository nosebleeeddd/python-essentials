# Ternary Operators

# used to make if statements more concise-----------------------

age = 12

adult = True if age >= 18 else False


# dont need long if statements
print("You are an adult!" if adult else "you are not an adult!")

# ---------------------------------------------------------------



# MULTIPLE TERNARY OPERATORS
number = 900

print("this number is very large" if number > 100 else "This number is quite large" if number > 50 else "This number is small but still positive." if number > 0 else "This number is not positive!")
