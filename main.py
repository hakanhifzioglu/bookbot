from stats import get_num_words,count_chars,list_char_count,sort_dict_list
import sys

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else :
        path_of_book = sys.argv[1] #"books/frankenstein.txt"
        text = get_book_text(path_of_book)
        count = get_num_words(text)
        chardict = count_chars(text)
        charlist = list_char_count(chardict)
        print("============ BOOKBOT ============")
        print(f"Analyzing book found at {path_of_book}...")
        print("----------- Word Count ----------")
        print(f"Found {count} total words")
        print("--------- Character Count -------")
        sorted = sort_dict_list(charlist)
        print("============= END ===============")

def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
    return file_contents


main()