def load_questions():
    questions = []

    try:
        with open("questions.txt", "r") as file:
            for line in file:
                data = line.strip().split("|")

                if len(data) == 6:
                    question = {
                        "question": data[0],
                        "options": data[1:5],
                        "answer": data[5].upper()
                    }
                    questions.append(question)

    except FileNotFoundError:
        print("Error: questions.txt file not found.")
        return []

    return questions


def start_quiz():
    questions = load_questions()

    if not questions:
        print("No questions available.")
        return

    score = 0

    print("=" * 50)
    print("         WELCOME TO THE PYTHON QUIZ GAME")
    print("=" * 50)

    for i, q in enumerate(questions, start=1):
        print(f"\nQuestion {i}: {q['question']}")

        option = "A"
        for choice in q["options"]:
            print(f"{option}. {choice}")
            option = chr(ord(option) + 1)

        while True:
            user_answer = input("Enter your answer (A/B/C/D): ").strip().upper()

            if user_answer in ["A", "B", "C", "D"]:
                break

            print("Invalid input! Please enter only A, B, C, or D.")

        if user_answer == q["answer"]:
            print("Correct!")
            score += 1
        else:
            correct_option = ord(q["answer"]) - ord("A")
            correct_answer = q["options"][correct_option]
            print(f"Wrong!")
            print(f"Correct Answer: {q['answer']}. {correct_answer}")

    print("\n" + "=" * 50)
    print(f"Quiz Completed!")
    print(f"Your Final Score: {score}/{len(questions)}")

    percentage = (score / len(questions)) * 100
    print(f"Percentage: {percentage:.2f}%")

    if percentage >= 80:
        print("Excellent Performance!")
    elif percentage >= 60:
        print("Good Job!")
    elif percentage >= 40:
        print("Keep Practicing!")
    else:
        print("Better Luck Next Time!")

    print("=" * 50)


if __name__ == "__main__":
    start_quiz()