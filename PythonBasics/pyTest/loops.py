# If else condition in Python
greeting = "Good Evening"
if greeting == "Good Evening":
    print("Condition matched")
    print("Second Line")
else:
    print("Condition not matched")
print("if else condition code is completed")

#for loop
obj = [2,3,5,7,9]
#Iterate through each value in the list and print output
for i in obj:
    print(i)
    print(i * 2)


# sum of first natural numbers 1+2+3+4+5 = 15
summation = 0
for j in range(1,6):
    summation = summation + j
    print(j)
print(summation)

# Iterate with specific count in range
print("*************************")
for k in range(1, 10, 5):
    print(k)

# Skipping first index
print("*******Skipping first index*******************")
for m in range(10):
    print(m)


