def get_num_words(file_content):
    splited=file_content.split()
    count=len(splited)
    return count

def count_chars(content):
    characterset = {}
    for char in content:
        newchar = char.lower()
        if newchar in characterset:
            characterset[newchar] += 1
        else :
            characterset[newchar] = 1
    return characterset

def list_char_count(dict_content):
    charlist =[]
    for char in dict_content:
        if char[0].isalpha():
           charlist.append({"char":char,"num":dict_content[char]})
    return charlist

def sort_on(dict):
    return dict["num"]

def sort_dict_list(dict_list):
    dict_list.sort(reverse=True,key=sort_on)
    for item in dict_list:
        print(f"{item["char"]}: {item["num"]}")