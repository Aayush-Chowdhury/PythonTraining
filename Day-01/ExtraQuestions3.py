full_name = "  Anjali Kumari Sharma  "

# 1. Remove leading and trailing spaces.
# 2. Convert the name into lowercase.
# 3. Split the name into individual words.
# 4. Generate a username using the first name and the first two characters of the last name.
# 5. Print the username.

username = full_name.strip().lower().split(" ")
print(username)
final_username = username[0] + "_" + username[2][:2]

print(final_username)