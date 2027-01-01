# Unpack a tuple of race finishers into the winner, the runner-up, and everyone else. 
# Then unpack only the first and last finishers.

finishers = ("Mia", "Leo", "Ava", "Sam", "Zoe")

first, runner_up, *rest = finishers

print(first,runner_up,rest)

first, *_, last = finishers
print(first,last)

