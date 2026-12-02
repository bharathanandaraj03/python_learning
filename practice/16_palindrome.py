def palindrome(str):
    if str == str[::-1]:
        return 1
    return 0

print(palindrome("madam"))