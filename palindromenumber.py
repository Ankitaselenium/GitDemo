num = 121
temp = num
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse *10 + digit
    num = num // 10

if temp == reverse:
    print(temp, "is a Palindrome")
else:
    print("Not Palindrome")
