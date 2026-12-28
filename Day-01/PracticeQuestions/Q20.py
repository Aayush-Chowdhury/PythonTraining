# Print a downward half-pyramid pattern using stars (*).

# * * * * * 
# * * * * 
# * * * 
# * * 
# * 

for i in range(5,0,-1):
    for j in range(i):
        print('*', end = '')
    print("\n")    