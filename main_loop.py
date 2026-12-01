# import rock_paper_scissors_lizard_spock.py 
# import play_rpsls


def teddy():
    print("running")
    player_select = input("press: r, y, g, b\n") # represents button color for now
    if player_select == "r":
        play_rpsls()
        teddy()
    if player_select == "y":
        print("y") #will eventually be code for tictactoe
    if player_select == "g":
        print("g") #pass #will eventually be code for simon says
    if player_select == "b":
        print("b") #pass #will eventually be code for fourth game
        
        
teddy()

        
