# Else Branches List comprehension
# Else for if condition is not met

# MAKE WORDS THAT STARTS WITH A UPPERCASE------------------------------------
words = ['automobile', 'car','anger', 'fox', 'anchor']



# if starts with a make word uppercase else just use word
words = [word.upper() if word.startswith('a') else word for word in words]

print(words)
#-----------------------------------------------------------------------------
