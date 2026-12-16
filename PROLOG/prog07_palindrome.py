def is_palindrome(data):
    return data == data[::-1]

s = "madam"
lst = [1, 2, 3, 2, 1]

if is_palindrome(s):
    print(s, "is a palindrome")
else:
    print(s, "is not a palindrome")

if is_palindrome(lst):
    print(lst, "is a palindrome")
else:
    print(lst, "is not a palindrome")
