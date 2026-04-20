# lambdas inside of a function


numbers = [10, 17, 23, 15, 17, 12, 20, 18, 28, 29]

# we map the function as lambda------------------------

squared_numbers = list(map(lambda x: x ** 2, numbers))

print(squared_numbers)

#------------------------------------------------------




# RETURN lambda as a callable function------------------------

def myfunction(num):
    return lambda x: x * num

ten_multiplier = myfunction(10)

print(ten_multiplier(54))

#------------------------------------------------------------
