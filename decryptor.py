def decryptor(key, ciphertext):
    plaintext = ""
    for c in ciphertext:
        if 'a' <= c <= 'z':
            newChar = ord(c) - key
            if newChar < ord('a'):
                newChar += 26
            plaintext += chr(newChar)
        else:
            plaintext += c
    return plaintext

ciphertext = "dmakdsymsjvas"

for i in range(1, 26):
    plaintext = decryptor(i, ciphertext)
    print("Key is:", i, "Text is:", plaintext)
