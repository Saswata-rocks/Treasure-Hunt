import image_display as i
import trap as t
import random as ra

# --- WRONG INPUT ----
def error():
    i.type_print("You have entered a wrong input. Please enter the correct input\n")

def crossroad():
    i.display_single_image("crossroad.JPG", label="CROSSROAD")
    i.type_print("\n Moving forward on the path, You have arrived at a crossroad.\n")
    i.type_print("There are two paths.\n")
    i.type_print("One going towards a cave and the other going towards the forest.\n")
    i.display_side_by_side("cave.png", "forest.jfif", label1="CAVE", label2="FOREST")
    choice1()

def choice1():
    i.type_print("\n Where do you want to go?\n")
    a=input("Type cave or forest\n").strip().lower()
    if a=="cave":
        cave()
    elif a=="forest":
        forest()
    else:
        error()
        choice1()

def cave():
    i.display_single_image("cave.png", label="CAVE")
    i.type_print("\n You have reached the cave's entrance. It's dark and gloomy.\n")
    choice2()

def choice2():
    a=input("Will you enter the cave or turn back? 'Y'/'back'\n").strip().lower()
    if a=="y":
        i.type_print("[cyan]You enter a dark, damp cave ecosystem.[reset]\n")
        i.type_print("You can't see anything. You search for something to light a fire.\n")
        i.type_print("You find a matchstick but nothing else to light a fire.\n")
        choice3()
    elif a=="back":
        crossroad()
    else:
        error()
        choice2()

def choice3():
    i.type_print("Will you move forward in the dark or turn back?\n")
    c=input("Type 'move' or 'back'.\n")
    if c=="move":
        i.type_print("Moving forward in the dark.\n")
        a=ra.choice(t.cave)
        a()
        grasslands()
    elif c=="back":
        cave()
    else:
        error()
        choice3()

def forest():
    i.display_single_image("forest.jfif", label="FOREST")
    i.type_print("\n [green]You step into a dece, spiraling forest biome.[reset]\n")
    choice5()

def choice5():
    a=input("Will you enter the forest or turn back? 'Y'/'back'\n").strip().lower()
    if a=="y":
        i.type_print("You have entered the forest.\n")
        i.type_print("...!AAWWUUU!!!\n")
        i.type_print("It's getting dark. Wolves are howling.\n")
        choice6()
    elif a=="back":
        crossroad()
    else:
        error()
        choice5()

def choice6():
    i.type_print("Will you move forward in the dark or turn back?\n")
    c=input("Type 'move' or 'back'.\n")
    if c=="move":
        i.type_print("Moving forward in the dark.\n")
        a=ra.choice(t.forest)
        a()
        mountain()
    elif c=="back":
        forest()
    else:
        error()
        choice6()
   
def mountain():
    i.display_single_image("mountain.jfif", label="MOUNTAIN")
    i.type_print("\n You arrived at the edge of the forest.\n")
    i.type_print("[grey]You reach the rocky mountain trail.[reset]\n")
    choice8()

def choice8():
    i.type_print("will you climb up or turn back?\n")
    b=input("Type 'up' or 'back'\n").strip().lower()
    if b=="up":
        i.type_print("You start climbing the mountain.\n")
        i.type_print("...!THUD!...!THUD!...!THUD!!!!\n")
        i.type_print("Rocks start rolling from above. You are in danger!\n")
        choice10()
    elif b=="back":
        forest()
    else:
        error()
        choice8()

def choice10():
    i.type_print("A rock came down rolling on your line of climbing.\n")
    b=input("Will you evade? 'Y'/'N'\n").strip().lower()
    if b=="y":
        a=ra.choice(t.mountain)
        a()
        i.type_print("You see an island in the middle of a lake down the mountain.\n")
        lake()
    elif b=="n":
        t.rock()
    else:
        error()
        choice10()

def grasslands():
    i.display_single_image("grassland.png", label="GRASSLAND")
    i.type_print("\n[green]You arrived at a vast grasslands. Cattle are grazing here and there.[reset]\n")
    choice12()

def choice11():
    i.type_print("!!----BONUS QUEST AVAILABLE___!!")
    a=input("Accept the bonus quest? 'Y'/'N'\n").strip().lower()
    if a=="y":
        i.type_print("----- BONUS MISSION -------")
        i.type_print("You see a flock of wolves coming slowly towards the herd of cattles.\n")
        choice9()
    elif a=="n":
        choice13()
    else:
        error()
        choice11()

def choice9():
    a=input("Will you save the cattle? 'Y'/'N'\n").strip().lower()
    if a=="y":
        t.wolf()
    elif a=="n":
        i.type_print("You quietly avoid them and escaped danger.\n")
        i.type_print("----- END OF BONUS MISSION -------")
    else:
        error()
        choice9()

def choice12():
    i.type_print("will you wait or turn back?\n")
    b=input("Type 'wait' or 'back'\n").strip().lower()
    if b=="back":
        cave()
    elif b=="wait":
        choice11()
        choice13()
    else:
        error()
        choice12()

def choice13():
    i.display_single_image("caravan.jfif", label="CARAVAN")
    i.type_print("\nYou see a few caravans crossing the grasslands.\n")
    b=input("Will you ask for help? 'Y'/'N'\n").strip().lower()
    if b=="y":
        caravan()
    elif b=="n":
        i.type_print("The caravans went past you.\n")
        choice14()
    else:
        error()
        choice13()

def choice14():
    i.type_print("Will you continue walking or turn back?\n")
    c=input("Type 'walk' or 'back'\n").strip().lower()
    if c=="walk":
        i.type_print("You continue walking across the grasslands.\n")
        a=ra.randint(0,10)
        if a in [1, 5]:
            t.wolf()
        if a in [3, 9]:
            t.robbers()
        lake()
    elif c=="back":
        grasslands()
    else:
        error()
        choice14()

def caravan():
    i.display_single_image("caravan.jfif", label="CARAVAN")
    i.type_print("\n You approach the caravan riders.\n")
    i.type_print("There are three caravan riders. One is Menon, Two is Lucy, Three is Harid.\n")
    choice15()

def choice15():
    i.type_print("Whoose caravan will you choose?.\n")
    c=input("Type '1', '2' or '3'.\n")
    if c=="1" or c=="3":
        a=ra.choice(t.grassland)
        a()
        lake()
    elif c=="2":
        t.escape4()
        lake()
    else:
        error()
        choice15()

def lake():
    i.type_print("[blue]You arrive safely at the shimmering lake docks.[reset].\n")
    i.type_print("There is an island in the midlle of the lake.\n")
    i.display_side_by_side("boat.png", "swimming.jpg", label1="BOAT", label2="SWIM")
    i.type_print("\n To reach the island you need to search for a boat or swim across the lake.\n")
    choice16()

def choice16():
    b=input("Type 'boat', 'back' or 'swim'.\n").strip().lower()
    if b=="boat":
        boat()
    elif b=="swim":
        swim()
    elif b=="back":
        choice17()
    else:
        error()
        choice16()

def choice17():
    i.display_single_image("crossroad.jfif", label="CROSSROAD")
    i.type_print("\n You have arrived at a crossroad.\n")
    i.type_print("There are two paths.\n")
    i.type_print("One going towards the grassland and the other going towards the mountain.\n")
    i.display_side_by_side("grassland.png", "mountain.jfif", label1="GRASSLAND", label2="MOUNTAIN")
    choice18()

def choice18():
    i.type_print("\n Where do you want to go?\n")
    a=input("Type grassland or mountain\n").strip().lower()
    if a=="grassland":
        choice19()
    elif a=="mountain":
        mountain()
    else:
        error()
        choice18()

def choice19():
    i.display_single_image("caravan.jfif", label="CARAVAN")
    i.type_print("\nYou see a few caravans crossing the grasslands.\n")
    b=input("Will you ask for help? 'Y'/'N'\n").strip().lower()
    if b=="y":
        f=ra.choice(t.grassland)
        f()
        i.type_print("You reach the grasslands.\n")
        grasslands()
    elif b=="n":
        i.type_print("The caravans went past you.\n")
        choice20()
    else:
        error()
        choice19()

def choice20():
    i.type_print("Will you continue walking or turn back?\n")
    c=input("Type 'walk' or 'back'\n").strip().lower()
    if c=="walk":
        i.type_print("You continue walking across the grasslands.\n")
        a=ra.randint(0,10)
        if a in [1, 5]:
            t.wolf()
        if a in [4, 9]:
            t.robbers()
        else:
            grasslands()
    elif c=="back":
        i.type_print("You turned back and reached the lake.\n")
        lake()
    else:
        error()
        choice20()

def boat():
    i.display_single_image("boat.png", label="BOAT")
    i.type_print("\n You walk along the shore and spotted a old boat.\n")
    i.type_print("You walked towards it. You got on the boat and start rowing.\n")
    hole()

def hole():
    i.type_print("!CREAK!...... WATER! ....WATER!!!!\n")
    i.type_print("!BAD LUCK!!\n")
    i.type_print("A part of the hull cracked! Water started entering the boat!\n")
    i.type_print("!!!!---!!!!!")
    i.type_print("You don't have the materials to mend the boat\n")
    i.type_print("Water fills up the boat. The boat sinks. You have to swim till the island.\n")
    i.display_single_image("swimming.jpg", label="SWIMMING")
    sea_monster()

def sea_monster():
    i.type_print("\n------!!!BOSS---- FIGHT!!!------\n")
    i.type_print("!!The guardian of the island awakens. It's a KRAKEN!!\n")
    i.type_print("!!GET READY TO FIGHT!!\n")
    t.boss_fight()
    island()
    
def swim():
    i.display_single_image("swimming.jpg", label="SWIMMING")
    i.type_print("\nYou started swimming across the lake.\n")
    sea_monster()

def island():
    i.display_single_image("island.JPG", label="ISLAND")
    i.type_print("\n You arrive at the island unharmed.\n")
    i.type_print("There is a castle on the island.\n")
    i.display_single_image("castle.jfif", label="CASTLE")
    choice21()

def choice21():
    a=input("Will you enter or turn back? 'Y' or 'back'\n").strip().lower()
    if a=="y":
        castle()
    elif a=="back":
        i.type_print("You swam across the lake.")
        lake()
    else:
        error()
        choice21() 

def castle():
    i.type_print("You enter the castle. Moving forward, you reach a big gate. You push it open.\n")
    i.type_print("!!---WELCOME CHALLENGERS---!!\n")
    i.type_print("YOU HAVE ATLAST REACHED THE LAST HURDLE.\n")
    i.type_print("THE ELEMENTAL GATE POWERS UP.\n")
    i.type_print("CHOOSE YOUR POWER WISELY.\n")
    i.type_print("YOUR NEXT CHOICE WILL DETERMINE YOUR FATE.\n")
    i.type_print("IF YOU ARE BRAVE, MOVE FORWARD AND CLAIM WHAT YOU DESIRE.")
    choice23()

def choice23():
    # Power Selection Menu
    i.type_print("🧙 CHOOSE YOUR POWER 🧙\n[1] FLAME\n[2] FOREST\n[3] ICE")
    choice = input("> ")

    if choice in t.battles:
        b = t.battles[choice]
        t.run_battle(b["p"], b["e"], b["ep"], b["ee"], b["c"])
    else:
        i.type_print("❌ Invalid selection. The elemental gate shuts down.")
        choice23()
    treasure()

def treasure():
    i.type_print("!!WITH YOUR OVERWHELMING VICTORY, YOU MOVE TOWARDS THE TREASURE ROOM!!\n")
    i.type_print("!!!!!----[gold]CONGATULATIONS[reset]-----!!!!!\n")
    i.type_print("!!![yellow]THE  LOCK IS TURNED, THE CHEST IS BARE \n YOU FOUND THE PRIZE THAT WAITS RIGHT THERE!!!\n")
    i.type_print("!!------[red]GAME OVER[reset]-----!!\n")
    import sys
    if '__main__' in sys.modules and hasattr(sys.modules['__main__'], 'end'):
        sys.modules['__main__'].end()
    else:
        sys.exit()
