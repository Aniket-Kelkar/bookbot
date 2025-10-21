def get_book_content(filepath):
    with open(filepath, encoding="utf-8") as f:
        file_content = f.read()
    return file_content

def get_character_count(file_content):
    characters = {}
    for chars in file_content:
        chars = chars.lower()
        if chars not in characters:
            characters[chars] = 0
        characters[chars] += 1
    return characters

def get_words_count(file_content):
    return len(file_content.split())

def sort_on(item):
    return item["num"]

def get_sorted_list(character_dictionary):
    list = []
    for key in character_dictionary:
        list.append({"name": key, "num": character_dictionary[key]})
    list.sort(reverse=True, key=sort_on)
    return list
