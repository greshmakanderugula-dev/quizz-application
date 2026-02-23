import random

# ---------- COLORS ----------
GREEN = "\033[92m"
RED = "\033[91m"
CYAN = "\033[96m"     # Audience Poll
YELLOW = "\033[93m"   # 50-50
RESET = "\033[0m"

# ---------- DATA STORED USING LISTS ----------
questions = [
    "Which keyword is used to define a function in Python?",
    "Which data type is immutable?",
    "Which symbol is used for comments in Python?",
    "What is the output of 2 ** 3?",
    "Which keyword is used to handle exceptions?",
    "Which function returns length of an object?",
    "Which data structure does not allow duplicates?",
    "Which keyword is used to create a class?",
    "Which operator is used for floor division?",
    "What is the output of type(10)?"
]

options = [
    ["def", "function", "define", "func"],
    ["List", "Tuple", "Set", "Dictionary"],
    ["#", "//", "/* */", "--"],
    ["6", "8", "9", "5"],
    ["try", "catch", "error", "handle"],
    ["len()", "size()", "count()", "length()"],
    ["List", "Tuple", "Set", "Dictionary"],
    ["class", "def", "object", "struct"],
    ["//", "/", "%", "**"],
    ["int", "<class 'int'>", "integer", "number"]
]

# 👉 DEFAULT ANSWER DATA (LIST)
answers = [
    "def",
    "Tuple",
    "#",
    "8",
    "try",
    "len()",
    "Set",
    "class",
    "//",
    "<class 'int'>"
]

# ---------- QUIZ FUNCTION ----------
def play_quiz(username):
    score = 0
    audience_used = False
    fifty_used = False

    index_list = list(range(10))
    random.shuffle(index_list)

    for level, i in enumerate(index_list, start=1):
        print(f"\nLevel {level}")
        print(questions[i])

        opts = options[i][:]
        random.shuffle(opts)

        for j, opt in enumerate(opts, 1):
            print(f"{j}. {opt}")
        print("5. Lifeline")

        choice = input("Select option (1-5): ")

        # ---------- LIFELINE ----------
        if choice == "5":
            if audience_used and fifty_used:
                print(RED + "Lifeline is disabled!" + RESET)
                continue

            print("\nLifeline Options:")
            print("1. Audience Poll")
            print("2. 50-50")

            sub = input("Select lifeline: ")

            # ----- Audience Poll -----
            if sub == "1":
                if audience_used:
                    print(RED + "This option is used, so it is not available!" + RESET)
                    continue

                audience_used = True
                print(CYAN + "\nAudience Poll Result:" + RESET)

                perc = [random.randint(10, 40) for _ in range(4)]
                total = sum(perc)
                perc = [(p * 100) // total for p in perc]

                for o, p in zip(opts, perc):
                    print(f"{o} : {p}%")

                ans = input("Select your final answer (1-4): ")
                selected = opts[int(ans) - 1]

            # ----- 50-50 -----
            elif sub == "2":
                if fifty_used:
                    print(RED + "This option is used, so it is not available!" + RESET)
                    continue

                fifty_used = True
                correct = answers[i]
                wrong = random.choice([o for o in opts if o != correct])

                print(YELLOW + "\n50-50 Options:" + RESET)
                print("1.", correct)
                print("2.", wrong)

                ans = input("Select your final answer (1/2): ")
                selected = correct if ans == "1" else wrong

            else:
                continue

        # ---------- NORMAL ANSWER ----------
        elif choice in ["1", "2", "3", "4"]:
            selected = opts[int(choice) - 1]
        else:
            continue

        # ---------- CHECK ANSWER ----------
        if selected == answers[i]:
            print(GREEN + "Congratulations! Correct Answer 🎉" + RESET)
            score += 1
        else:
            print(RED + "Wrong Answer ❌" + RESET)

    # ---------- FINAL RESULT ----------
    percentage = (score / 10) * 100
    print("\n----------------------------")
    print(f"Final Score : {score}/10")
    print(f"Percentage  : {percentage}%")
    print("----------------------------")

# ---------- MAIN PROGRAM ----------
while True:
    username = input("\nEnter your name: ")
    print(f"\nAll the best for your exam {username}")

    play_quiz(username)

    again = input("\nDo you want to play again (Yes/No): ").lower()
    if again == "yes":
        print(f"\nOk, all the best {username}")
    else:
        print("\nThank you for participation")
        break
