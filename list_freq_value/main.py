# Different ways to find the
# most frequent value in a list.
# COUNTER counts
# MAX return largets number in iterable

from collection import Counter

mylist = [1,2,3,4,1,2,1,2,3,4,1,2,3,1,2,3]


# COUNTER -----------------------------------------
# gets most common occurences by rank in list of tuples
counter = Counter(mylist)
# [0] unpacks the second, [0] accesses the value, [1] is freq
x = counter.most_common(1)[0]
print(f"Value: {x[0]}, Frequency: {x[1]}")

#---------------------------------------------------------




# MAX ---------------------------------------------------
# key tells it what to choose as metric
# set gets no duplicates
print(max(set(mylist), key=mylist.count))
#print(max(mylist, key=mylist.count))

        #-----Example----
most_frequent = max(set(mylist), key=mylist.count)
frequency = mylist.count(most_frequent)

print(most_frequent, frequency)

#-------------------------------------------------------




# BASIC --------------------------------------------------
current_max = 0
current_val = None
for x in mylist:
    if mylist.count(x) > current_max:
        current_max = mylist.count(x)
        current_val = x


print(f"Value : {current_val}, Occurences: {current_max}")

#----------------------------------------------------------
