# #  Write a program to check if a given number is a palindrome (reads the same forwards and backwards)

# def reverse(n):
#     num = n
#     reverse = 0
#     while num>0:
#         digit = num%10
#         reverse = (reverse*10) + digit
#         num//=10
#     return reverse    

# print(reverse(345))


# def palindrome(n):
#     return reverse(n) == n

# print(palindrome(343))

# #Method 2

number = 343
str_number = str(343)
reversed_number = str_number[::-1]

if str_number == reversed_number:
    print("Palindrome")
else:
    print("Not Palindrome")    