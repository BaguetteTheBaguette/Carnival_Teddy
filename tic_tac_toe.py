import random

board = "|0|1|2|\n|3|4|5|\n|6|7|8|\n"
player1 = "o"
teddy = "x"

# dictionary that maps the spaces 0-8 to the correct index in the board string
SPACES = {i: board.find(str(i)) for i in range(9)}

# returns the index of the space in the board string
def get_index(space):
    return SPACES[space]

# checks all winning combinations to see if either player has won
def check_winner():
    wins = [
        [0, 1, 2], # across
        [3, 4, 5],
        [6, 7, 8],
        [0, 3, 6], # down
        [1, 4, 7],
        [2, 5, 8],
        [0, 4, 8], # diagonal
        [2, 4, 6]
    ]

    # checks each winning combination to see if either player has all three spaces
    for row in wins:

        # checks if all three spots in the current winning line belong to Player 1
        if all(board[get_index(i)] == player1 for i in row):
            print("Player 1 wins!")
            return player1
        
        # checks if all three spots in the current winning line belong to Teddy
        if all(board[get_index(i)] == teddy for i in row):
            print("Teddy wins!")
            return teddy

    # continues game
    return False

# checks for tie!!!
def is_tie():
    # if none of the digits 0-8 are left on the board, it's a tie
    return all(board[get_index(i)] in [player1, teddy] for i in range(9))

# prints the board with the cursor position highlighted
def print_board_with_cursor(cursor):
    idx = get_index(cursor)
    current_char = board[idx]
    display_board = board[:idx] + f"[{current_char}]" + board[idx + 1:]
    print(display_board)

# chooses space for player to mark with cursor
def choose_space():
    cursor = 0
    
    # starts cursor on open space
    while board[get_index(cursor)] in [player1, teddy]:
        cursor = (cursor + 1) % 9

    while True:
        print_board_with_cursor(cursor)
        action = input("Move left with 'd' and right with 'a', press Enter to select: ").strip().lower()

        # move right
        if action == "d":
            cursor = (cursor + 1) % 9
            # Skip spaces that already have an 'o' or 'x'
            while board[get_index(cursor)] in [player1, teddy]:
                cursor = (cursor + 1) % 9

        # move left
        if action == "a":
            cursor = (cursor - 1) % 9
            # Skip spaces that already have an 'o' or 'x'
            while board[get_index(cursor)] in [player1, teddy]:
                cursor = (cursor - 1) % 9

        # enter
        elif action == "":
            if board[get_index(cursor)] == str(cursor):
                return cursor
            else:
                print("That space is already taken!")

# player chooses space; checks to see if space is available
#def choose_space():
    while True:
        space = input("Choose a space (0-8): ")
        if space.isdigit() and int(space) in range(9):
            space_num = int(space)

            # makes sure the space is free
            if board[get_index(space_num)] == str(space_num):
                return space_num
            else:
                print("That space is already taken! Pick another.")
        else:
            print("Invalid input. Please enter a number between 0 and 8.")

# teddy chooses random space
def teddy_move():
    # finds all spaces (0-8) that are still available on the board and randomly chooses one
    open_spaces = [i for i in range(9) if board[get_index(i)] == str(i)]
    return random.choice(open_spaces)

# play game!!!
def play_game():
    global board
    print("Welcome to Tic Tac Toe!")
    print(board)

    # loop turns until game over
    while True:
        # player 1 turn
        player1_move = choose_space()
        idx1 = get_index(player1_move)
        board = board[:idx1] + player1 + board[idx1 + 1:]
        print(board)
        
        if check_winner():
            break
        if is_tie():
            print("It's a tie!")
            break
            
        # teddy turn
        print("Teddy is choosing...")
        teddy_choice = teddy_move()
        idx2 = get_index(teddy_choice)
        board = board[:idx2] + teddy + board[idx2 + 1:]
        print(board)
        
        if check_winner():
            break
        if is_tie():
            print("It's a tie!")
            break

    # play again!
    winner = check_winner()
    if winner == player1 or winner == teddy or is_tie():
        print("Play again? (y/n)")
        play_again = input().strip().lower()
        if play_again == "y":
            board = "|0|1|2|\n|3|4|5|\n|6|7|8|\n"  # resets board
            play_game()
        else:
            print("Thanks for playing!")
            return

play_game()