words=input("Enter a words: ")
consonants="bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ"
count=0
for i in words:
    if i in consonants:
        count+= 1
print("consonants:",count)
