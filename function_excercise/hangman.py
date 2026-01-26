question = "hello world"
question = question.lower()
attempt = -1
guessed = [" "]
attempts = [
    """
        +=======+
        |       |
        |       |
        O       |
                |
                |
                |
                |
            ---------
""",
    """
        +=======+
        |       |
        |       |
        O       |
        |       |
                |
                |
                |
            ---------
""",
    """
        +=======+
        |       |
        |       |
        O       |
       /|       |
                |
                |
                |
            ---------
""",
    """
        +=======+
        |       |
        |       |
        O       |
       /|\      |
                |
                |
                |
            ---------

""",
    """
        +=======+
        |       |
        |       |
        O       |
       /|\      |
        /       |
                |
                |
            ---------
""",
    """
        +=======+
        |       |
        |       |
        O       |
       /|\      |
        /\      |
                |
                |
            ---------
""",
]


def failed_attempt(attempt):
    print("Failed!!")
    print(f"{5-attempt} Attempts Left")
    print(attempts[attempt])


def show_guessed(guessed):
    guessed_print = []
    for char in question:
        if char == " ":
            guessed_print.append(char)

        if char in guessed:
            guessed_print.append(char)

        else:
            guessed_print.append("_")
    for items in guessed_print:
        print(items, end=" ")
    print("\n")

    if "_" not in guessed_print:
        print("Congrats You won")
        return True
    else:
        return False


while attempt < 5:
    input_character = input("Enter your character:\t")
    if input_character in guessed:
        print("You already guessed that number")
    elif input_character in question.lower():
        guessed.append(input_character)
        victory = show_guessed(guessed)
        if victory:
            break

    elif input_character not in question.lower():
        attempt += 1
        failed_attempt(attempt=attempt)
        if attempt == 5:
            print("You Lost")
            break
    else:
        print(f"input valid character")
