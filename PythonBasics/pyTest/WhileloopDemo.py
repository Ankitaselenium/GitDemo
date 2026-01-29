it = 5
while it > 1:
    print(it)
    it = it - 1
print("while loop execution is done")

# suppose you don't want to print 3
it1 = 4
while it1 > 1:
    if it1 != 3:
        print(it1)
    it1 = it1 - 1

# To check and break the execution when 3 is present in the loop
print("while loop execution is broken")
it2 = 4
while it2 > 1:
    if it2 == 3:
        break
    print(it2)
    it2 = it2 - 1

# Use continue keyword to skip current iteration and proceed to next iteration
print("while loop execution is done with continue keyword")
it3 = 10
while it3 > 1:
    if it3 == 9:
        it3 = it3 - 1
        continue
    if it3 == 3:
        break
    print(it3)
    it3 = it3 - 1