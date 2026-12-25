import random
import json

words = {
    "apple": "A round fruit with red, green, or yellow skin.",
    "book": "A set of written or printed pages.",
    "water": "A clear liquid that people drink.",
    "sun": "The star that gives light and heat to Earth.",
    "student": "A person who studies at a school or university.",
    "university": "An educational institution for higher learning."
}

stats = {
    "quizzes": 0,
    "correct": 0,
    "wrong": 0
}

file_name = "data.json"


def load_data():
    global words, stats

    try:
        with open(file_name, "r") as file:
            data = json.load(file)

            words = data.get("words", words)
            stats = data.get("stats", stats)

        print("Your previous data has been loaded!")

    except FileNotFoundError:
        print("No saved data found. Starting with the default words.")

    except json.JSONDecodeError:
        print("The data file is empty or invalid. Starting with default data.")


def save_data():
    data = {
        "words": words,
        "stats": stats
    }

    with open(file_name, "w") as file:
        json.dump(data, file, indent=4)

    print("Your data has been saved!")

def normalize_text(text):
    text = text.lower().strip()
    text = text.rstrip(".,!?;:")
    text = "".join(text.split())
    return text


def show_menu():
    print("\nSmart Flashcard:)")
    print("1. Add a new word")
    print("2. Show all words")
    print("3. Start quiz")
    print("4. Remove a word")
    print("5. Show statistics")
    print("6. Search for a word")
    print("7. Exit")


def add_word(words):
    word = input("Enter a new word: ").strip().lower()

    if not word:
        print("Word cannot be empty!")
        return

    if word in words:
        print("Word already exists!")
        return

    meaning = input("Enter the English definition: ").strip()

    if not meaning:
        print("Definition cannot be empty!")
        return

    words[word] = meaning
    save_data()
    print("Word added successfully!")


def show_words(words):
    if not words:
        print("No words found!")
        return

    for i, (word, meaning) in enumerate(words.items(), start=1):
        print(f"{i}. {word} → {meaning}")

    print(f"\nTotal words: {len(words)}")


def start_quiz(words, stats):
    if not words:
        print("No words found!")
        return

    questions = list(words.items())
    random.shuffle(questions)

    correct = 0
    wrong = 0
    wrong_words = []

    print("\nQuiz Started😎")

    for i, (word, meaning) in enumerate(questions, start=1):
        print(f"\nQuestion {i} of {len(questions)}")

        answer = input(
            f"What is the meaning of '{word}'? "
        )

        if normalize_text(answer) == normalize_text(meaning):
            print("Correct!")
            correct += 1

        else:
            print(f"Wrong! Correct answer: {meaning}")
            wrong += 1
            wrong_words.append((word, meaning))

  
    accuracy = (correct / len(questions)) * 100

    print("\nQuiz Results")
    print(f"Total Questions: {len(questions)}")
    print(f"Correct Answers: {correct}")
    print(f"Wrong Answers: {wrong}")
    print(f"Accuracy: {accuracy:.2f}%")

    print("\nYou can see your wrong answers")

    if wrong_words:
        for word, meaning in wrong_words:
            print(f"{word} → {meaning}")
    else:
        print("Perfect! You answered all questions correctly.")

    stats["quizzes"] += 1
    stats["correct"] += correct
    stats["wrong"] += wrong

    save_data()


def remove_word(words):
    if not words:
        print("No words found!")
        return

    word = input("Enter a word to remove: ").strip().lower()

    if word in words:
        del words[word]
        save_data()
        print("Word removed successfully!")
    else:
        print("Word not found!")


# Search for a word
def search_word(words):
    if not words:
        print("No words found!")
        return

    word = input("Enter a word to search: ").strip().lower()

    if word in words:
        print(f"\nWord: {word}")
        print(f"Meaning: {words[word]}")
    else:
        print("Word not found!")


def show_statistics(stats):
    if stats["quizzes"] == 0:
        print("No quizzes completed yet!")
        return

    total = stats["correct"] + stats["wrong"]
    accuracy = (stats["correct"] / total) * 100

    print("\n===== Your Statistics =====")
    print(f"Total Quizzes: {stats['quizzes']}")
    print(f"Total Questions: {total}")
    print(f"Correct Answers: {stats['correct']}")
    print(f"Wrong Answers: {stats['wrong']}")
    print(f"Accuracy: {accuracy:.2f}%")

    if accuracy >= 90:
        print("Excellent! Keep it up!")
    elif accuracy >= 70:
        print("Great job!")
    elif accuracy >= 50:
        print("Good! Keep practicing.")
    else:
        print("You need more practice!")

def main():
    load_data()

    while True:
        show_menu()

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_word(words)

        elif choice == "2":
            show_words(words)

        elif choice == "3":
            start_quiz(words, stats)

        elif choice == "4":
            remove_word(words)

        elif choice == "5":
            show_statistics(stats)

        elif choice == "6":
            search_word(words)

        elif choice == "7":
            save_data()
            print("Goodbye! See you next time!")
            break

        else:
            print("Invalid option! Try again.")


if __name__ == "__main__":
    main()
