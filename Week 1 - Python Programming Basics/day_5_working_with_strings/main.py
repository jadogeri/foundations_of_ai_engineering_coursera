import re
from common.utils import print_header, print_toc_entry, print_sub_section


def clean_text(text):
    # Remove punctuation (anything that is not a word character or whitespace)
    text = re.sub(r"[^\w\s]", "", text)
    # Remove extra spaces
    text = " ".join(text.split())
    # Convert to lowercase
    return text.lower()


def is_palindrome(text):
    # Keep only alphanumeric characters and convert to lowercase
    cleaned = "".join(char.lower() for char in text if char.isalnum())
    return cleaned == cleaned[::-1]


def count_vowels(text):
    vowels = "aeiouAEIOU"
    return sum(1 for char in text if char in vowels)


def redact_emails(text, replacement="[REDACTED_EMAIL]"):
    email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    return re.sub(email_pattern, replacement, text)


def reverse_words(sentence):
    return " ".join(sentence.split()[::-1])


def main():
    print_header("Week 1, Day 5: Working with Strings & Regular Expressions")

    # =========================================================================
    # SECTION 1: STRING MANIPULATION & COMMON METHODS
    # =========================================================================
    print_toc_entry(1, "String Manipulation & Common String Methods")

    # Sub-section 1: Concatenation, Slicing & F-Strings
    print_sub_section(1, "Demo 1: Concatenation, Slicing & F-String Formatting")
    first = "Hello"
    second = "World"
    concatenated = first + " " + second
    print("Concatenated :", concatenated)

    sample_text = "Python Programming"
    print("Original Text:", sample_text)
    print("Slice [0:6]  :", sample_text[0:6])
    print("Slice [-11:] :", sample_text[-11:])

    name = "Alice"
    age = 25
    formatted_msg = f"My name is {name} and I am {age} years old."
    print("F-String     :", formatted_msg)

    # Sub-section 2: Split, Join, Replace & Strip
    print_sub_section(2, "Demo 2: Split, Join, Replace & Strip Methods")
    sentence = "Python is fun"
    words = sentence.split()
    print("Split list   :", words)
    print("Joined ('|') :", "|".join(words))

    lang_text = "I love Java"
    updated_lang = lang_text.replace("Java", "Python")
    print("Replaced     :", updated_lang)

    messy_text = "    Hello, World    "
    print(f"Before strip : '{messy_text}'")
    print(f"After strip  : '{messy_text.strip()}'")

    # =========================================================================
    # SECTION 2: REGULAR EXPRESSIONS (PATTERN MATCHING)
    # =========================================================================
    print_toc_entry(2, "Regular Expressions (re Module)")

    # Sub-section 1: Finding & Masking Digits
    print_sub_section(1, "Demo 3: Extracting & Masking Phone Digits with re.findall & re.sub")
    contact_text = "Contact me at 123-456-7890"
    digits_found = re.findall(r"\d+", contact_text)
    masked_contact = re.sub(r"\d", "X", contact_text)

    print("Original Text :", contact_text)
    print("Digits Found  :", digits_found)
    print("Masked Output :", masked_contact)

    # =========================================================================
    # SECTION 3: HANDS-ON EXERCISES
    # =========================================================================
    print_toc_entry(3, "Hands-on Exercises")

    # Sub-section 1: Exercise 1 - Text Cleaner
    print_sub_section(1, "Exercise 1: Text Cleaner (Punctuation, Spaces & Lowercase)")
    raw_input = "    Hello World!!! Welcome to Python, programming...    "
    cleaned_output = clean_text(raw_input)
    print(f"Raw Text     : '{raw_input}'")
    print(f"Cleaned Text : '{cleaned_output}'")

    # Sub-section 2: Exercise 2 - Palindrome Checker
    print_sub_section(2, "Exercise 2: Palindrome Checker")
    test_phrases = ("madam", "Python", "A man, a plan, a canal: Panama")
    for phrase in test_phrases:
        status = "is a palindrome" if is_palindrome(phrase) else "is NOT a palindrome"
        print(f"'{phrase}' -> {status}")

    # =========================================================================
    # SECTION 4: ADDITIONAL PRACTICE
    # =========================================================================
    print_toc_entry(4, "Additional Practice")

    # Sub-section 1: Practice 1 - Count Vowels in a String
    print_sub_section(1, "Practice 1: Count Vowels in a String")
    vowel_sample = "Natural Language Processing in Python"
    print(f"Text        : '{vowel_sample}'")
    print("Vowel Count :", count_vowels(vowel_sample))

    # Sub-section 2: Practice 2 - Find & Replace Email Addresses with Regex
    print_sub_section(2, "Practice 2: Find and Redact Email Addresses")
    email_sample = "Reach support at help@example.com or sales@company.org for details."
    print("Original :", email_sample)
    print("Redacted :", redact_emails(email_sample))

    # Sub-section 3: Practice 3 - Reverse Words in a Sentence
    print_sub_section(3, "Practice 3: Reverse Words in a Sentence")
    word_rev_sample = "Python is great for AI engineering"
    print("Original :", word_rev_sample)
    print("Reversed :", reverse_words(word_rev_sample))


if __name__ == "__main__":
    main()
