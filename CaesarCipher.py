def caesar_cipher(words,shift):
    result = ""


    for i in range(len(words)):
        char = words[i]

        if (char.isupper()):
            result += chr((ord(char) + shift-65) % 26 + 65)

        else:
            result += chr((ord(char) + shift - 97) % 26 + 97)

    return result


print(caesar_cipher("Hello World!", 5))
print(caesar_cipher("abc", 3))
print(caesar_cipher("xyz", 2))