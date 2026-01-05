# Neel Jadav (501314903)
# Sun. Nov. 24, 2024
# CPS 109 Project

'''
A teenage explorer named Leandro boards a small boat and sets out across the ocean. 
But as the captain passes out, the journey rapidly takes a dangerous turn, leaving the boat adrift in the wide open ocean. 
You now have the responsibility of leading Leandro to safety while making important choices.
You will have to make decisions in the face of obstacles including frightening predators like Chompers the shark. 
There are three ways to deal with the shark: hiding in the boat, swimming away, or attacking it. 
Every choice you make will affect Leandro's destiny, and each action puts him in danger or closer to survival.
After defeating the shark, you can either eat its flesh to increase power or use its fin as a paddle. 
Making the right choices will lead Leandro to civilization, concluding his incredible journey.
The problem that this code will fix is the problem of boredom!

'''

import random # importing the random module to allow us to use the random function
import time # importing the time module to allow us to display text in a certain manner

# save game results to a file
def save_game(player_name, player_health, inventory, shark_health):
    with open("oceans_adventure_ending.txt", "w") as f:
        f.write(f"Player: {player_name}\n") # writing the player's name to the file
        f.write(f"Player Health: {player_health}\n") # writing the player's final health to the file
        f.write(f"Inventory: {', '.join(inventory)}\n") # writing what the player has in their inventory after the adventure finishes
        f.write(f"Shark Helath: {shark_health}\n") # writing the shark's health to the file

# displays options after defeating the shark
def display_options(options):
    while True:
        for i, option in enumerate(options, 1): # using a for loop with enumerate to print each option with its corresponding number (its index, starting at 1)
            print(f"{i}. {option}")
        try:
            return int(input("Choose your option by choosing one of the numbers (1 or 2): ")) # get and return the player's choice
        except ValueError: # if user doesn't input a number, then except the ValueError error and ask user to re-enter the option
            print("Invalid input.\n")

# handling the shark encounter
def shark_encounterment(player_health, shark_health, inventory):
    while player_health > 0: # execute the loop while the player still has some health
        print(f"\nYour Health: {player_health}, Shark's Health: {shark_health}")
        print("Actions: ATTACK, SWIM AWAY, or HIDE")
        
        users_action = input("Choose any of the above actions: ").lower() # turns users' input into lowercase
        
        if users_action == "attack": # if the user chooses attack
            shark_damage = random.randint(5, 25) # randomly generate a number to represent the damage the shark has taken
            shark_health -= shark_damage # subtract the shark's health 
            print(f"You attacked Chompers, dealing {shark_damage} damage!")
            if shark_health <= 0:
                shark_health = 0 # set shark health to zero
                print("You defeated Chompers!")
                return player_health, shark_health, inventory # returns your health and shark's health back to the main function, stops the while loop as well
            else:
                shark_attack = random.randint(5, 25) # generate a random number to represent as the damage the shark makes on you
                player_health -= shark_attack # subtract your health with the shark's attack number
                print(f"Chompers attacks back at you, dealing {shark_attack} damage! Be careful with your attacks!")
        
        elif users_action == "swim away":
            escape_probability = round(random.random(), 2) # generates a random decimal number rounded to 2 decimal places from 0-1
            if escape_probability > 0.5: # if you get lucky and generate a number higher than 0.5, you escape chompers
                print("You successfully swam away from Chompers! Chompers tries to follow you but ends up crashing into the boat and fortunately for you, he dies.")
                return player_health, shark_health, inventory # returns player_health, shark_health and inventory back to the main function, stops the while loop as well
            elif escape_probability == 0.5: # if you get lucky and roll exactly 0.5, then you get a special intem in your inventory
                print("Wow, would you look at your luck, you found a secret and special item at the front of the boat! And suddenly, Chompers is dead!")
                inventory.append("Cheque for a million dollars")
            else:
                print("You failed to escape and Chompers attacks you!")
                player_health -= 20 # subtract 20 from player_health if you are not lucky and generate a number less than 0.5
        
        elif users_action == "hide":
            print("You hide in the boat. Chompers circles your boat but doesn't attack.")
            player_health -= 5  # staying in the boat reduces confidence and moral, so subtract a small amount of health from player_health
        else:
            print("Invalid choice. Please choose: ATTACK, SWIM AWAY, or HIDE")

    print("\nYou given way to your injuries. Game over.") # this will print if the player_health is 0 or less
    player_health = 0
    return player_health, shark_health, inventory # returns to main function # returning player health, shark health, and inventory to the main function

# shark death deicision function
def shark_death_decision(player_health, inventory):
    print("\nChoose your next step:")
    options = ["Use shark fin as a paddle", "Consume shark meat for strength"] # list of options
    choice = display_options(options) # calling the function that allows the user to choose an option
    
    while True:
        if choice == 1:
            inventory.append("Fin Paddle")
            print("You crafted two paddles from Chompers' massive fin and rowed away to safety!")
            return player_health, inventory
        elif choice == 2:
            player_health += 20
            if player_health > 100: # if player_health goes above 100, then set it to 100 since the maximum health the user can have is 100
                player_health = 100
            inventory.append("Shark Meat")
            print("You consuemd Chompers' meat and gained some strength! This gave you enough health to swim back to safety!")
            return player_health, inventory
        else:
            print("Invalid choice. Please enter a valid choice (1 or 2)")

# function that checks if the user inputted a valid name
def valid_name():
    while True:
        player_name = input("Enter name: ")
        if player_name.isalpha() and player_name[0].isupper(): # checks if the name the user inputted contains only letters in the alphabet and the first letter is uppercase
            return player_name
        else:
            print("Invalid name. Your name must contain letters, no numbers or spaces, and the first letter must be uppercase.\n")
    
# main function, game logic
def main():
    
    # initializing variables
    player_health = 100
    inventory = []
    shark_health = 100
    
    player_name = valid_name() # call the valid_name function as player_name

    print(f"\nWelcome, {player_name}! You have been left stranded in the middle of the ocean after the captain of your boat suddenly fainted.")
    print("You must survive and find your way back to civilization, or else you die! Good luck!")
    time.sleep(5) # every print statement after this will be delayed, allowing the user to read the above print statements before continuing
    
    print("\nA dangerous shark named Chompers is approaching your boat!")

    # calls the shark encounter function
    player_health, shark_health, inventory = shark_encounterment(player_health, shark_health, inventory)
    
    if player_health > 0:
        player_health, inventory = shark_death_decision(player_health, inventory) # if the user escapes and kills the shark, then call the post_shark_decision function
        
        print("\nCongratulations! You completed your adventure.")
        print(f"Final player_health: {player_health}, Shark player_health: {shark_health}, Inventory: {', '.join(inventory)}")
    else:
        player_health = 0 # set player_health to 0 if it is negative
        print("Unfortunately, you didn't end up completing your adventure. Better luck next time!")
        print(f"Final player_health: {player_health}, Shark player_health: {shark_health}, Inventory: {', '.join(inventory)}")
    
    print("All the information about your game is stored in a file called 'oceans_adventure_ending'! Hope you enjoyed and thanks for playing!")
    
    # save the game results
    save_game(player_name, player_health, inventory, shark_health)

# run the game
if __name__ == "__main__":
    main()