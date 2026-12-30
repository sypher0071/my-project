file = open("mohan.txt","w")
file.write("my name is brij mohan")
file.close
file = open("mohan.txt","r")
content = file.read()
print(content)