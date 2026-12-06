
LOWER_ALPHABETS = "abcdefghijklmnopqrstuvwxyz"
UPPER_ALPHABETS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def writeFile(Filename: str, Content: str) -> None:
    with open(Filename, 'w', encoding="UTF-8") as file:
        file.write(Content)


def askRows() -> str:
    rows = []
    while True:
        row = input("Insert row(empty stops): ")
        if row == "":
            break
        rows.append(row)
    return "\n".join(rows)


def shiftCharacter(Character: str, Alphabets: str, Shift: int = 13) -> str:
    if Character not in Alphabets:
        return Character
    index = Alphabets.index(Character)
    shifted_index = (index + Shift) % len(Alphabets)
    return Alphabets[shifted_index]


def rot13(Content: str) -> str:
    result = []
    for char in Content:
        if char in LOWER_ALPHABETS:
            result.append(shiftCharacter(char, LOWER_ALPHABETS))
        elif char in UPPER_ALPHABETS:
            result.append(shiftCharacter(char, UPPER_ALPHABETS))
        else:
            result.append(char)
    return "".join(result)


def main() -> None:
    print("Program starting.\n")
    print("Collecting plain text rows for ciphering.")
    plain_text = askRows()
    ciphered_text = rot13(plain_text)

    print("\n#### Ciphered text ####")
    print(ciphered_text)
    print("\n#### Ciphered text ####")

    filename = input("Insert filename to save: ")
    if filename == "":
        print("File name not defined.")
        print("Aborting save operation.")
    else:
        writeFile(filename, ciphered_text)
        print("Ciphered text saved!")

    print("Program ending.")


if __name__ == "__main__":
    main()
