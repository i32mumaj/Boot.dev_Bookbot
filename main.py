from stats import word_count, character_count, sorted_dict_list, print_list
import sys

def get_book_text(filepath: str) -> str:
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents

def main():

    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    path = sys.argv[1]
    text = get_book_text(path)
    print("============ BOOKBOT ============")
    print("Analyzing book found at {path}...")
    print("----------- Word Count ----------")
    print(f"Found {word_count(text)} total words")
    print("--------- Character Count -------")
    print_list(sorted_dict_list(character_count(text)))
    print("============= END ===============")

main()