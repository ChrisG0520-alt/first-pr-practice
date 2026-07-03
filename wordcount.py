import sys


def count_words(text):
    return len(text.split())


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 wordcount.py \"some text\"")
        sys.exit(1)
    print(count_words(sys.argv[1]))
