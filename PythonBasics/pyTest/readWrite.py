file = open('test.txt')
# Read contents of the test.txt file
#print(file.read(5))
#file.close()

# readLines method
for line in file.readlines():
    print(line)