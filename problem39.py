string=input("Enter the name")

string=string.lower()

reversed_string=string[::-1]

if string == reversed_string:
    print("yes,this is pelindrome")

else:
    print("This is not a pelindrome")