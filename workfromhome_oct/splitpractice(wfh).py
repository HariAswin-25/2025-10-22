sentence="Emma_is_a_data_scientist"
words=sentence.split("_")
for i in words:
    print(i)

#using loops and conditions

sentence = "Emma_is_a_data_scientist"

words=""
for char in sentence:
    if char!="_":
        words+=char
    else:
        print(words)
        words="" 
print(words) 