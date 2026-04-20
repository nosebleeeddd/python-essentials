# Different ways of formatting

name = "mike"
age = 25
myFavNumber = 14.231324

#print("hello my name is " + name + " and i am " + str(age) + " years old!")
#print("hello my name is %s and i am %d years old! %.2f is my fav number" % (name, age, myFavNumber))
#print("hello my name is {} and i am {} years old!".format(name, age))

# fstring
print(f"Hello i am {name} and i am {age} years old!")

print(f"Hello my name is {name} and i am {age} my fav number is {myFavNumber:.2f}!")

# not practical but u can pass code
#print(f"Hello i am {name} and i am {age if age % 2 == 0 else 7} years old!")

