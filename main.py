import sys

from stats import get_number_of_words, get_char_count, sort_list_of_dicts


arguments = sys.argv

if len(arguments) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

file_path = arguments[1]

def get_book_text(file_path):
    with open(file_path, "r") as f:
        file_contents = f.read()
    return file_contents


def main():
    book_content = get_book_text(file_path)
    num_words = get_number_of_words(book_content)
    char_count = get_char_count(book_content)
    sorted_list = sort_list_of_dicts(char_count)
    print(
        f"============ BOOKBOT ============\n"
        f"Analyzing book found at {file_path}...\n"
        f"----------- Word Count ----------\n"
        f"Found {num_words} total words\n"
        f"--------- Character Count -------"
    )
    for d in sorted_list:
        char = d["char"]
        count = d["num"]
        if char.isalpha():
            print(f"{char}: {count}")
    print(
        f"============= END ==============="
    )


main()

