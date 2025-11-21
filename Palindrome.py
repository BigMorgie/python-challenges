def is_palindrome(s):
    
    cleaned=''.join(s.split()).lower()
    
    return cleaned == cleaned[::-1]

print(is_palindrome("Racecar"))
print(is_palindrome("hello"))
print(is_palindrome("a man a plan a canal Panama"))
print(is_palindrome("Never Odd or Even"))