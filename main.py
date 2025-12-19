def get_book_text(file_path):
    with open(file_path, "r") as f:
        file_contents = f.read()
    return file_contents


def get_number_of_words(text):
    word_list = text.split()
    return len(word_list)


def main():
    book_content = get_book_text("books/frankenstein.txt")
    num_words = get_number_of_words(book_content)
    print(f"Found {num_words} total words")


main()

