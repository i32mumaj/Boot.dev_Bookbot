from typing import TypedDict

class CharacterCount(TypedDict):
    char: str
    num: int

def sort_on(n):
    return n["num"]

def word_count(text: str) -> int:
    return len(text.split())

def character_count(text: str) -> dict:
    ret_v = {}
    for word in text:
        if word.lower() in ret_v:
            ret_v[word.lower()] += 1
        else:
            ret_v[word.lower()] = 1
    return ret_v

def sorted_dict_list(n: dict) -> list:
    ret_v = []
    for k,v in n.items():
        par: CharacterCount = {'char' : k, 'num' : v}
        ret_v.append(par)
    ret_v.sort(reverse=True, key=sort_on)
    return ret_v

def print_list(l: list):
    for entry in l:
        if entry['char'].isalpha():
            print(f"{entry['char']}: {entry['num']}")

"""

{
 'a' : 1000,
 'b' : 5,
 'c' : 9
}

"""