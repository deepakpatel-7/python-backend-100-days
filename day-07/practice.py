#Leartning strings

name = "Deepak Patel"
email = "Deepakpatel69999@gMail.com"

message = """Hello ! 
Welcome to my 100 days of developer journey 
Let's Learn Together """

# print(message[5])
# print(name[-3])

# print(name[0:2])
# print(name[7:12])
# print(name[::-1])

# print(name[::2]) #every second character


# print(len(name))


#--------String concatentaion---------------

first_name = "Deepak"
last_name = "Patel"

full_name = first_name + " " + last_name

# print(full_name)

#upper(), lower() and strip()

# print(name.upper())
# print(email.lower())

newemail = "  Deepak@Example.com  "

# print(newemail.strip())
# print(newemail.strip().lower())

#replace()

message = "I love Java "

new_message = message.replace("Java","Python")
# print(new_message)

text = "Python is fun"

# print(text.replace(" ", "-"))
# print(text)

#----- split()---------

sentence = " I am learning the python "
words = sentence.split()
# print(words)


#-------join()--------
words = ["I", "am", "learning", "Python"]

sentence = " ".join(words)

# print(sentence)

mwords = ["python", "backend", "developer"]

result = "-".join(mwords)

# print(result)


#-------------startswith() and endswith()-----------
filename = "profile.png"

print(filename.startswith("profile"))
print(filename.endswith(".png"))

#Strings are immutable,

# name = "Deepak"

# name[0] = "d" # error

