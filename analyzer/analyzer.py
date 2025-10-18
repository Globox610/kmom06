def amount_of_lines(file):
    file_text_list = open_file_list(file)
    for index, line in enumerate(file_text_list, start=1):
        counter = index
    print(counter)

def amount_of_words(file):
    file_text = open_file_full_string(file)
    words_in_list = file_text.split(" ")
    counter = 0
    for index, line in enumerate(words_in_list, start=1):
        counter = index
    print(counter)

def amount_of_letters(file):
    file_text = open_file_full_string(file)
    counter = 0
    for letter in file_text:
        if letter.isalpha():
            counter += 1
    print(counter)

def word_frequency():
    pass

def letter_frequency():
    pass

def open_file_full_string(file):
    try:
        with open(f"analyzer/{file}", "r") as f:
            return f.read()
    except FileNotFoundError:
        print(file + " not found")

def open_file_list(file):
    try:
        with open(f"analyzer/{file}", "r") as f:
            return f.readlines()
    except FileNotFoundError:
        print(file + " not found")



def all_info():
    amount_of_lines()
    amount_of_words()
    amount_of_letters()
    word_frequency()
    letter_frequency()
    pass