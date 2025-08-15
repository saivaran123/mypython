def is_palindrome(str):
    return str == str[::-1]
input_str = "sai"
if is_palindrome(input_str):
    print(f"{input_str} is a palindrome")
else:
    print(f"{input_str} is not a palindrome")
