a = input("enter a character: ")
if a.isalpha():
    print("the character is alphabet")
    if a in 'aeiouAEIOU':
        print("the character is vowel")