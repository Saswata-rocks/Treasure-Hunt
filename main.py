print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
playing=True
while playing:
    print("Welcome to Treasure Island.\n")
    print("Your mission is to find the treasure.\n")
    print("You're at a cross road. Where do you want to go?\n")
    direction=input("Type left or right\n").lower()
    if direction=="left":
        print("You've come to a lake. There is an island in the middle of the lake.\n")
        direction=input("Type wait to wait for a boat. Type swim to swim across.\n").lower()
        if direction=="wait":
            print("You arrive at the island unharmed. There is a house with three doors.\n")
            colour=input("One red, one yellow, one blue. Which colour do you choose?\n").lower()
            if colour=="red":
                print("There is fire.You got burned. You died. Game over.\n")
            elif colour=="blue":
                print("It's too cold.You got frozen. You died. Game over.\n")
            else:
                print("Congratulations, you win! You have found the treasure.\n")
        else:
            print("There are sharks in the water. You got eaten. Game over.\n")
    else:
        print("There is no island.\n")
    print("Do you want to play again?\n")
    restart=input("Type Y or N\n").lower()
    if restart !="y":
        playing =False
        print("Thanks for playing! Good Bye.\n")
        input("Press Enter to close the window")