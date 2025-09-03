import sys
import math
import re

def cipher_text(plain_text):
    text = plain_text.replace(" ", "").lower()
    text = re.sub(r"[^a-z0-9]", "", text)
    print(text)
    root_r = math.sqrt(len(text))
    r = math.floor(root_r)
    if root_r - r > 0:
        c = r + 1
    else:
        c = r
    if c * r < len(text):
        r = c
    splitted_strings = [text[count*c:(count+1)*c] for count in range(r)]

    encoded_text = []
    for column in range(c):
        temp_text = ""
        for row in range(r):
            # check if the character exists
            try:
                temp_text += splitted_strings[row][column]
            except:
                temp_text += " "
        encoded_text.append(temp_text)

    print(" ".join(encoded_text))
    return " ".join(encoded_text)


if __name__ == "__main__":
    args = sys.argv[1:]
    cipher_text(args[0])
