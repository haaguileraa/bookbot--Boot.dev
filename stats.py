NUM_KEY = "num"

def count_words(text):
    return len(text.split())

def count_repeated_characters(text):
    text = text.lower()
    chars_in_text = set(text)
    result = dict()
    for character in chars_in_text:
        result[character] = text.count(character)
    return result

def sort_on(items):
    return items[NUM_KEY]

def sorted_list_from_dict(chars_dict):
    result = []
    for character, count in chars_dict.items():
        result.append({"char": character, NUM_KEY: count},)
    result.sort(reverse=True, key=sort_on)
    return result
