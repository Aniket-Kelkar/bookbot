from stats import get_book_content
from stats import get_character_count
from stats import get_sorted_list
from stats import get_words_count
import sys

def output(filepath, words_count, sorted_list):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {filepath}")
    print("----------- Word Count ----------")
    print(f"Found {words_count} total words")
    print("--------- Character Count -------")
    for items in sorted_list:
        if items["name"].isalpha():
            print(f"{items["name"]}: {items["num"]}")
    print("============= END ===============")

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    filepath = sys.argv[1]
    file_content = get_book_content(filepath)
    words_count = get_words_count(file_content)
    result = get_character_count(file_content)
    sorted_list = get_sorted_list(result)
    output(filepath,words_count, sorted_list)

main()
