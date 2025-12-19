def get_number_of_words(text):
    word_list = text.split()
    return len(word_list)


def get_char_count(text):
    text = text.lower()
    char_counts = {}
    for char in text:
        if char not in char_counts:
            char_counts[char] = 1
        else:
            char_counts[char] += 1
    return char_counts

