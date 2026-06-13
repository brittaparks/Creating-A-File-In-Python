#I'm creating 2 files with this code, to be referenced in later projects. 
#The first is created using with open(), which doesn't requiring closing later, but automatically closes. 
#The second is created using file = open and closed with file.close() at the end of the code.

#file 1
with open("Python_code_1.txt", "w") as f:
    f.write("Britt was here\n")
    f.write("Here again")

#file 2
file = open("Python_code_2.txt.", "w")
file.write("Britt was here\n")
file.write("Here I am again")
file.close()
