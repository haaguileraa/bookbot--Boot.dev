import sys
from stats import count_words, count_repeated_characters, sorted_list_from_dict

def get_book_text(path_to_file):
    with open(path_to_file) as f:
        return f.read()

def print_list_of_chars(char_list):
    for item in char_list:
        character = item["char"] 
        if character.isalpha():
            count = item["num"]
            print(f"{character}: {count}")

def parse_book_path():
    args = sys.argv
    if len(args) != 2:
        print(f"Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    return args[1]

def main():
    path_to_file = parse_book_path()
    print("============ BOOKBOT ============")
    text = get_book_text(path_to_file)
    print(f"Analyzing book found at {path_to_file}")
    num_words = count_words(text)
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    chars_dict = count_repeated_characters(text)
    print("--------- Character Count -------")
    ordered_list = sorted_list_from_dict(chars_dict)
    print_list_of_chars(ordered_list)
    print("============= END ===============")
    

if __name__ == "__main__": 
    main()
