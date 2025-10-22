str1="Python"
reverse=""
for i in str1:
    reverse=i+reverse
print(reverse)


#Using an inbuilt function or slicing

str1 = "Python"
reverse=''.join(reversed(str1))  
print(reverse)
