import sys
if len(sys.argv) == 2:
    text = sys.argv[1]
    print("User provided value:", text)
else:
    text = "gadag"
    print("No input value, using default:", text)
string_text = text[::-1]
if text == string_text:
    print("Palindrome")
else:
    print("Not a palindrome")
