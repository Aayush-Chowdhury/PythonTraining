#  Find the first occurrence of a specific value in a list and replace it with a new value.

l = [5, 10, 15, 20, 25]
target = 20
replace =  200
flag = False

index = 0

for i in range(0,len(l)):
    if l[i]==target:
      index = i
      flag = True
      break

if flag:
   l[index] = replace

print(l)