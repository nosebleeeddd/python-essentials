# Lambda


# Basic single parameter------
mysquare = lambda x: x * x

print(mysquare(5))
#-----------------------------


# Multiple parameters----------------
mysum = lambda x, y: x + y

print(mysum(5, 6))
#------------------------------------


# * ANY AMOUNT OF PARAMETERS----------
mysum = lambda *args: sum(args)

print(mysum(80, 32, 48, 100, 434))
#-------------------------------------



# ONE LINER that we call directly----
print((lambda x: x ** 3)(5))
#------------------------------------
