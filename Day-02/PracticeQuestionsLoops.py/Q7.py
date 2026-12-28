# Given a list of numbers, iterate through it and print numbers that satisfy these conditions:

# The number must be divisible by five.
# If the number is greater than 150, skip it and move to the next.
# If the number is greater than 500, stop the loop entirely.

numbers = [12, 75, 150, 180, 145, 525, 50]
i = 0
numbers = [12, 75, 150, 180, 145, 525, 50]
i = 0

while i < len(numbers):

    if numbers[i] > 500:
        break

    if numbers[i] > 150:
        i += 1
        continue

    if numbers[i] % 5 == 0:
        print(numbers[i])

    i += 1
