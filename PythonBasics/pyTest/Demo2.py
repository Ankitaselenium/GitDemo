values = [1,2,"ankita",4,5]
print(values[0])
print(values[3])

# To count the size of the list
print(values[-1])

# To get sublist values i.e if we want o/p only 2 , ankita by using index of the value
print(values[1:3])

# To insert new string shrestha after ankita in above list
values.insert(3, "shrestha")
print(values)

# To add new variable at the end eg: "End" then we use append
values.append("End")
print(values)

# To update "ankita" to "ANKITA"
values[2] = "ANKITA"
print(values)

# To delete one index - the value of 0th index in the list will get deleted
del values[0]
print(values)

# Python Data Type-Tuple Examples
val = (1, 2, "ankita", 4.7)
print(val[1])

# It will throw error as change of value is not allowed in tuple data type
#val[2]="ANKITA"
#print(val)

# Dictionary
dic = {"a": 3, 4: "bcd" , "c" : "hello world"}
print(dic[4])
print(dic["c"])
print(dic["a"])


dict = {}
dict["firstname"] = "Ankita"
dict["lastname"] = "Shrestha"
dict["age"] = 25
print(dict)
print(dict["firstname"])

