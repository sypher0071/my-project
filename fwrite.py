file = open("mohan.txt","a")
file.write("from ghaziabad")
file.close
file = open("mohan.txt","r")
newone = file.read()
print(newone)