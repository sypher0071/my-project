a = int(input("enter a number:"))
if a > 40:
    print("the student has passed")
    if a > 80:
        print("student has passed with first class with distinction")
    else:
        print("student has passed with second class")
else: 
    print("the student has failed")
    