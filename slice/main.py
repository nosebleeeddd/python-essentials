# slice
# none specifies a end point

numbers = [10, 59, 34, 20, 21, 23, 13, 54]


#SLICE -------------------------------------
# None goes till list is done
LASTFOUR = slice(-4, None)
FIRSTFOUR = slice(4)

print(numbers[FIRSTFOUR])
print(numbers[LASTFOUR])

#-------------------------------------------



# EVERY OTHER ------------------------------
# prints every other element
EVERY_OTHER = slice(0, None, 2)
print(numbers[EVERY_OTHER])

# ------------------------------------------
