# Write a program to extract each digit from an integer in the reverse order.

def reverse(n):
    num = n
    reverse = 0
    while num>0:
        digit = num%10
        reverse = (reverse*10) + digit
        num//=10
    return reverse    

print(reverse(345))