# can print a list backwords

values = [1,2,3,4,5,6,7,8]




# NO METHOD WAY ---------------------------------------
#revlist = []
#Kfor index in range(len(values)):
#    revlist.append(values(len(values) - index -1])

#print(revlist)

#---------------------------------------------------




# REVERSE METHOD --------------------------------------

values = values.reverse()
print(values)

#------------------------------------------------------



# gives a reversed version, doesnt save changes

values = list(reversed(values))
# able to override by storing in values =
list(reversed(values))

print(values)

#------------------------------------------------------





# END OF A SLICE METHOD -------------------------------
values = [::-1]

print(values)

#-------------------------------------------------------
