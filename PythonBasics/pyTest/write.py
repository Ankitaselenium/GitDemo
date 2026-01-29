# read the file and store all the lines in list
# Reverse the list
# Write the list back to the file

with open("test.txt", "r") as reader: # This will open and close the test.txt file automatically
    content = reader.readlines()
    reversed(content)
    with open("test.txt", "w") as writer:
        for line in reversed(content):
            writer.write(line)