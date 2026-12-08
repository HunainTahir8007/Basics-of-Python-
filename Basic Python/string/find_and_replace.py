import re

def find_and_replace(text, find, replace, case_sensitive=True):
    if not isinstance(text, str) or text.strip() == "":
        raise ValueError("The text cannot be empty.")
    if not isinstance(find, str) or find == "":
        raise ValueError("The 'find' text cannot be empty.")
    if not isinstance(replace, str):
        raise ValueError("The 'replace' text must be a string.")

    flags = 0 if case_sensitive else re.IGNORECASE

    pattern = re.escape(find)
    count = len(re.findall(pattern, text, flags))
    new_text = re.sub(pattern, lambda m: replace, text, flags=flags)

    return new_text, count


new , cnt = find_and_replace("Hello today i am writing code in python" , "code" , "program")
print("NEW TEXR :- " , new)
print("Count    :- " , cnt)