# f = open("names.txt")
# print(f.read(6))
# print(f.read())


# # print(f.readline())
# # print(f.readline())

# for line in f:
#     print(line)
#     f.close()

# try:
#     f = open("names_list.txt")
#     print(f.read())
# except:
#     print("Doesnt exist")
# finally:
#     f.close() 

f = open("names_list.txt","a")
f.write("Aayush")
f.close()

with open("names_list.txt","r") as f:
    print(f.read())

with open("notes.txt", "w", encoding="utf-8") as f: 
    f.write("Arun,IT\n") 
    f.writelines(["Priya,IT\n", "Rahul,HR\n"]) 
  
with open("notes.txt", encoding="utf-8") as f: 
    print(repr(f.read()))                # the whole file as one string 
  
with open("notes.txt", encoding="utf-8") as f: 
    print(f.readline().strip())          # one line 
  
with open("notes.txt", encoding="utf-8") as f: 
    for line in f:                       # line by line: works for huge files 
        name, dept = line.strip().split(",") 
        print(name, "->", dept) 