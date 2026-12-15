# Week 7: string manipulation stages and puzzle helpers.

import random

WORDS = ["python", "castle", "window", "forest", "bridge", "guitar", "dinosaur", "umbrella"]
REVEAL_ANSWERS = False


def clean(s):
    return s.strip().lower()


def redact(answer):
    return "<hidden>" if not REVEAL_ANSWERS else answer


def StringManipulationReverse(word):
    return word[::-1]


def StringManipulationUpperLowerLowered(word):
    word.upper()
    return word.lower()


def StringManipulationTitleCase(word):
    sentence = f"{word} is great"
    return sentence.title()


def StringManipulationSwapcase(text):
    return text.swapcase()


def StringManipulationStrip(sample):
    return sample.strip()


def StringManipulationLstrip(sample):
    return sample.lstrip("-")


def StringManipulationCentre(text):
    return text.center(20, "-")


def StringManipulationStartsEnds(word, pre, suf):
    return (
        "yes" if word.startswith(pre) else "no",
        "yes" if word.endswith(suf) else "no",
    )


def StringManipulationFindIndex(s, sub):
    return s.find(sub), s.index(sub)


def StringManipulationCount(word, ch):
    return word.count(ch)


def StringManipulationSplitJoin(csv):
    return "-".join(csv.split(','))


def StringManipulationSplitlinesJoin(poem):
    return ';'.join(poem.splitlines())


def StringManipulationZfill(n):
    return n.zfill(5)


def StringManipulationCharTests(s):
    return (
        s.isalpha(),
        s.isdigit(),
        s.isalnum(),
        s.isspace(),
        s.islower(),
        s.isupper(),
        s.istitle(),
    )


def stage1(word):
    print("Upper:", word.upper())
    print("Lower:", word.lower())
    print("Capitalized:", word.capitalize())
    print("Title:", word.title())
    print("Swapcase:", word.swapcase())
    print("Reversed:", word[::-1])
    print("Length:", len(word))
    print("Contains 'a':", "a" in word)


def stage2(word):
    print("Trimmed:", word.strip())
    print("Left trim:", word.lstrip("-"))
    print("Right trim:", word.rstrip("-"))
    print("Replaced:", word.replace(" ", "_"))
    print("Count of 'a':", word.count("a"))
    print("Starts with 'py':", word.startswith("py"))
    print("Ends with 'on':", word.endswith("on"))


def stage3(text):
    print("Split:", text.split(","))
    print("Joined:", "-".join(text.split(",")))
    print("Lines:", text.splitlines())
    print("Clean:", clean(text))
    print("Padded:", "42".zfill(5))


def stage4():
    score = 0
    for _ in range(5):
        word = random.choice(WORDS)
        answer = word.upper()
        guess = input(f"Type this word in uppercase: {answer}\nAnswer: ")
        if clean(guess) == clean(answer):
            print("Correct")
            score += 1
        else:
            print("Incorrect.", redact(answer))
    print(f"Score: {score}/5")


def main():
    print("String Manipulation Lab")
    print("1. Enter a word")
    print("2. Split/join a comma-separated line")
    print("3. Play stage 4 game")

    choice = input("Choose 1-3: ").strip()
    if choice == "1":
        word = input("Enter a word: ").strip()
        stage1(word)
        stage2(word)
        stage3(word)
    elif choice == "2":
        text = input("Enter comma-separated text: ").strip()
        stage3(text)
    elif choice == "3":
        stage4()
    else:
        print("Invalid choice")


if __name__ == "__main__":
    main()
