import pyperclip
LETTERS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'


def main():
    myMessage = "Ali"
    myKey = "Mohamed"
    myMode = input("Enter mode (encrypt/decrypt): ").lower()

    if not myKey or not myKey.isalpha():
        print("Error: The key must contain English letters only.")
        return

    if myMode == 'encrypt':
        translated = encryptMessage(myKey, myMessage)

    elif myMode == 'decrypt':
        translated = decryptMessage(myKey, myMessage)

    else:
        print("Error: Mode must be encrypt or decrypt.")
        return

    print("Result:")
    print(translated)
    pyperclip.copy(translated) 
    print()
    print('The message has been copied to the clipboard.') 


def encryptMessage(key, message):
    return translateMessage(key, message, 'encrypt')


def decryptMessage(key, message):
    return translateMessage(key, message, 'decrypt')


def translateMessage(key, message, mode):
    translated = []
    keyIndex = 0
    key = key.upper()

    for symbol in message:
        num = LETTERS.find(symbol.upper())

        if num != -1:
            keyNum = LETTERS.find(key[keyIndex])

            if mode == 'encrypt':
                num += keyNum

            elif mode == 'decrypt':
                num -= keyNum

            num %= len(LETTERS)

            if symbol.isupper():
                translated.append(LETTERS[num])

            elif symbol.islower():
                translated.append(LETTERS[num].lower())

            keyIndex += 1

            if keyIndex == len(key):
                keyIndex = 0

        else:
            translated.append(symbol)

    return ''.join(translated)


if __name__ == '__main__':
    main()
