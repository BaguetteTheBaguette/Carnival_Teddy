import random

blue_button = "b"
green_button = "g"
red_button = "r"
yellow_button = "y"

def simon_says():
    print("Welcome to Simon Says!")
    print("Repeat the sequence of colors by entering the first letter of each color.")
    print("Colors: Blue (b), Green (g), Red (r), Yellow (y)")
    
    sequence = []
    round_num = 1
    
    while True:
        # add a new random color to the sequence
        new_color = random.choice([blue_button, green_button, red_button, yellow_button])
        sequence.append(new_color)
        
        # display the current sequence to player
        print(f"Round {round_num}: {''.join(sequence)}")
        
        # get player input
        player_input = input("Enter the sequence: ").strip().lower()
        
        # check if player input matches sequence
        if player_input == ''.join(sequence):
            print("Correct! Get ready for the next round.")
            round_num += 1
        else:
            print(f"Incorrect! The correct sequence was: {''.join(sequence)}")
            break

simon_says()