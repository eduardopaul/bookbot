from stats import get_number_of_words, get_char_count


def get_book_text(file_path):
    with open(file_path, "r") as f:
        file_contents = f.read()
    return file_contents


def main():
    book_content = get_book_text("books/frankenstein.txt")
    num_words = get_number_of_words(book_content)
    char_count = get_char_count(book_content)
    print(f"Found {num_words} total words")
    print(char_count)


main()

