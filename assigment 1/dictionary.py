import json
import os

DEFAULT_DICTIONARY = {
    "hello": "hei",
    "world": "maailma",
    "cat": "kissa",
    "dog": "koira",
    "house": "talo"
}

DICTIONARY_FILE = "dictionary.json"


def load_dictionary():
    if not os.path.exists(DICTIONARY_FILE):
        print("Dictionary file not found. Using default dictionary.")
        return DEFAULT_DICTIONARY.copy()

    try:
        with open(DICTIONARY_FILE, "r", encoding="utf-8") as f:
            dictionary = json.load(f)
        print(f"Dictionary loaded from '{DICTIONARY_FILE}'.")
        return dictionary
    except json.JSONDecodeError:
        print("Error: Dictionary file is corrupted. Using default dictionary.")
        return DEFAULT_DICTIONARY.copy()
    except Exception as e:
        print(f"Error loading dictionary: {e}. Using default dictionary.")
        return DEFAULT_DICTIONARY.copy()


def save_dictionary(dictionary):
    try:
        with open(DICTIONARY_FILE, "w", encoding="utf-8") as f:
            json.dump(dictionary, f, indent=2, ensure_ascii=False)
        print(f"Dictionary saved to '{DICTIONARY_FILE}'.")
    except PermissionError:
        print(f"Error: No permission to save '{DICTIONARY_FILE}'.")
    except Exception as e:
        print(f"Error saving dictionary: {e}")


def main():
    print("=== Dictionary Application ===")
    print("Press Enter with no input to exit.\n")

    dictionary = load_dictionary()

    while True:
        word = input("\nEnter a word (or empty to quit): ").strip().lower()

        if word == "":
            break

        if word in dictionary:
            print(f"Translation: {dictionary[word]}")
        else:
            print("Word not found. Please input a definition.")
            definition = input(f"Enter definition for '{word}' (or empty to cancel): ").strip()

            if definition == "":
                print("Cancelled. Word was not added.")
            else:
                dictionary[word] = definition
                print(f"Added: '{word}' = '{definition}'")

    save_dictionary(dictionary)
    print("Goodbye!")


if __name__ == "__main__":
    main()
