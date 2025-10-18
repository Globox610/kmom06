import analyzer

def main():
    running = True
    current_file = "phil.txt"
    while (running):
        choice = input("--> ")
        match choice:
            case "lines":
                analyzer.amount_of_lines(current_file)
            case "words":
                analyzer.amount_of_words(current_file)
            case "letters":
                analyzer.amount_of_letters(current_file)
            case "word_frequency":
                pass
            case "letter_frequency":
                pass
            case "all":
                pass
            case "change":
                pass
            case "q":
                exit()



def prompt_menu():
    print("Choose following commands "
    "-------------------------------"
    "lines - analyze amount of lines"
    "words - analyze amount of words"
    "letters - analyze amount of letters"
    "word_frequency - 7 most common words"
    "letter_frquency - 7 most common letters"
    "all - full analysis of file"
    "change - choose file to analyze"
    "q - quit program")

if __name__ == "__main__":
    main()