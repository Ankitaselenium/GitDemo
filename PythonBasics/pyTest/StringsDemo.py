str = "RahulShettyAcademy.com"
str1 = "Consulting firm"
str2 = "RahulShetty"
str3 = "RahulabcShetty"

print(str[1])
# Print substring i.e. only Rahul
print(str[0:5])

#Concatenate above string with another string
print(str + str1)

# To check whether str2 is present in str or not
print(str2 in str)

# To check whether str3 is present in str or not
print(str3 in str)

# To split str on basis of "."
var = str.split(".")
print(var)
print(var[0])
print(var[1])

# To trim white spaces in the beginning and at the end
str4 = " great "
print(str4.strip())
print(str4.lstrip())
print(str4.rstrip())