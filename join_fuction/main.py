# Join function
# can make a collection into a string
words = ['hey!', 'Subscribe', 'to', 'pewdiepie!']


# Join Function -------------------------------
sentence = " ".join(words)

print(sentence)


# No Join Function -----------------------------
sentence = ""
for word in words:
    sentence += word + " "

print(sentence)

#-----------------------------------------------
