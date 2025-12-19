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


def sort_list_of_dicts(char_count):
    list_of_dicts = []
    for char, count in char_count.items():
        list_of_dicts.append({"char": char, "num": count})
    list_of_dicts.sort(key=lambda d: d["num"], reverse=True)
    return list_of_dicts

