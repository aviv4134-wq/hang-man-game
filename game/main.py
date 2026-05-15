LIST_OF_WORDS = [
    "apple", "banana", "orange", "grape", "melon",
    ]

def choose_a_word(list_of_words):
    import random
    word = random.choice(list_of_words)
    return word
def count_of_gusses(word):
    return len(word)

def hide_the_word(word) ->list:
    hide_word = []
    for c in word:
        hide_word.append('_')
    return hide_word

def show_attempts_number_and_hidden_word(hidden_word,max_tries):
    hidden_word = ''.join(hidden_word)
    print(f'you have {max_tries} attempts ')
    print(hidden_word)



def is_user_input_valid(user_input):
    if not user_input.isalpha() or len(user_input) != 1 or not user_input.isascii() :
        print('error enter only one an English letter')
        return False
    return True

def is_user_already_guess(user_guess,letters_already_choose:list):
    if user_guess in letters_already_choose:
        print(f'you already guess this letter {user_guess} ')
        return False
    return True

def manage_user_input(guessed_words:list):
    while True:
         user_guess = input('guess a letter:  ')
         if not is_user_input_valid(user_guess):
             continue
         elif not is_user_already_guess(user_guess,guessed_words):
             continue
         guessed_words.append(user_guess)
         return user_guess.lower()



def check_if_guess_correct(chosen_word,user_gusess):
    if user_gusess in chosen_word:
        return True
    return False

def word_status_update(chosen_word,word_status:list,user_guess):
    for i in range(len(chosen_word)):
        if chosen_word[i] == user_guess:
            word_status[i] = user_guess

def check_if_user_win(word_status):
    if '_' not in word_status:
        return True
    return False


def print_for_good_shot():
    print('good shot\n')

def check_results(max_tries):
    if max_tries == 0:
        return False
    return True

def ending_message(result_game,chosen_word):
    if result_game:
        print(f'You win\nThe word is {chosen_word}')
    else:
        print(f'you lost\nThe word is {chosen_word}')


#אוחזים לאחר ניחוש נכון
#בניית פונקצייה שתשנה את את הרשימה



def main():
    print('Welcome to Hangman Game')
    chosen_word = choose_a_word(LIST_OF_WORDS)
    word_status = hide_the_word(chosen_word)
    max_tries = count_of_gusses(chosen_word)
    guessed_words = []
    win_flag = False


    while max_tries != 0 and not win_flag :
               show_attempts_number_and_hidden_word(word_status,max_tries)
               user_guess = manage_user_input(guessed_words)
               if check_if_guess_correct(chosen_word,user_guess):
                   word_status_update(chosen_word,word_status,user_guess)
                   print_for_good_shot()
                   if check_if_user_win(word_status):
                       win_flag = True
               else:
                    max_tries -= 1
                    print('not in the word\n')
    result_game = check_results(max_tries)
    ending_message(result_game, chosen_word)






main()

print('the end')
