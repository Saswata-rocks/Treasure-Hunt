import time
import image_display as i

# --- PIT TRAP ----
def pit():
    i.type_print("THUD!...AAAHHH!!\n")
    i.type_print("!!BAD LUCK!!!\n")
    i.type_print("You stumbled upon a rock while moving and fell into a pit.\n")
    i.type_print("The pit is too deep. You tried to climb out.\n")
    i.type_print("You failed!!\n")
    i.type_print("-------\n")
    i.type_print("You died of starvation. GAME OVER!!!!\n")
    import sys
    if '__main__' in sys.modules and hasattr(sys.modules['__main__'], 'end'):
        sys.modules['__main__'].end()
    else:
        sys.exit()


def escape1():
    i.type_print("THUD!...AAAHHH!!\n")
    i.type_print("!!BAD LUCK!!!\n")
    i.type_print("You stumbled upon a rock while moving and fell into a pit.\n")
    i.type_print("The pit is not too deep. You tried to climb out.\n")
    i.type_print("You succeeded!! You again start walking.\n")

# --- SNAKE TRAP ----
def snake():
    i.type_print("CRUNCH!!...SSSSHHH...SSSHHHH..!!\n")
    i.type_print("!!BAD LUCK!!!!!\n")
    i.type_print("You stepped on a snake. It's poisonous. The snake bit you.\n")
    i.type_print("Venom starts spreading throughout your body. Your head ache's\n")
    i.type_print("You faint and start foaming.\n")
    i.type_print("-------\n")
    i.type_print("You died of poison. GAME OVER!!!!\n")
    import sys
    if '__main__' in sys.modules and hasattr(sys.modules['__main__'], 'end'):
        sys.modules['__main__'].end()
    else:
        sys.exit()


def escape2():
    i.type_print("CRUNCH!!...SSSSHHH...SSSHHHH..!!\n")
    i.type_print("!!BAD LUCK!!!!!\n")
    i.type_print("You stepped on a snake. The snake tried to bite you but missed.\n")
    i.type_print("The snake fled. You got lucky!! You again start walking.\n")

# --- CLIFF TRAP ----
def cliff():
    i.type_print("....AAAHHH!!\n")
    i.type_print("!!BAD LUCK!!!\n")
    i.type_print("You reached the end of a cliff and fell down.\n")
    i.type_print("-------\n")
    i.type_print("You died. GAME OVER!!!!\n")
    import sys
    if '__main__' in sys.modules and hasattr(sys.modules['__main__'], 'end'):
        sys.modules['__main__'].end()
    else:
        sys.exit()


def escape3():
    i.type_print("...OOHHH!\n")
    i.type_print("You reached the end of a cliff.\n")
    i.type_print("You were lucky!! You didn't fell down. You turned and again started walking.\n")

cave=[pit, escape1, snake, escape2, cliff, escape3]

# --- WOLF TRAP ----
def wolf():
    i.type_print("AAUUUU!!...!SHIT!!!\n")
    i.type_print("!!BAD LUCK!!!\n")
    i.type_print("!!You got spotted.The wolves starts chasing you.\n")
    i.type_print("You tried to outrun them but failed. You died. GAME OVER!!!\n")
    import sys
    if '__main__' in sys.modules and hasattr(sys.modules['__main__'], 'end'):
        sys.modules['__main__'].end()
    else:
        sys.exit()


forest=[pit, escape1, snake, escape2, cliff, escape3, wolf]

# --- CARAVAN TRAP---
def rider():
    i.type_print("The caravan owner turned out to be a criminal.\n")
    i.type_print("You got robbed and killed. Game over.\n")
    import sys
    if '__main__' in sys.modules and hasattr(sys.modules['__main__'], 'end'):
        sys.modules['__main__'].end()
    else:
        sys.exit()


def escape4():
    i.type_print("The caravan owner turned out to be good.\n")
    i.type_print("You reached a lake safely.\n")

grassland=[rider, escape4]

def robbers():
    i.type_print("HHAAREE...RERERE...RERERERE...!!\n")
    i.type_print("Robbers attack you. You got robbed and killed. Game over.\n")
    import sys
    if '__main__' in sys.modules and hasattr(sys.modules['__main__'], 'end'):
        sys.modules['__main__'].end()
    else:
        sys.exit()


def rock():
    i.type_print("You tried to evade but failed. You got hit by the rock.\n")
    i.type_print("....AAAHHH!!\n")
    i.type_print("!!BAD LUCK!!!\n")
    i.type_print("You fell from the mountain. You died. Game over.\n")
    import sys
    if '__main__' in sys.modules and hasattr(sys.modules['__main__'], 'end'):
        sys.modules['__main__'].end()
    else:
        sys.exit()


def escape5():
    i.type_print("You tried to evade and succeeded. You survived.\n")
    i.type_print("You climbed the mountain successfully!!\n")

mountain=[rock, escape5]

def boss_fight():
    import time

    import random

    hp = 100
    supplies = 3

    i.type_print("🦑 GAME START: THE BEAST OF BLACKWATER LAKE 🦑")
    i.type_print("\nYou row your small wooden skiff into the center of the mist-shrouded lake.")
    time.sleep(2)
    i.type_print("Suddenly, the water bubbles violently as a colossal KRAKEN 🐙 rises, blocking the moon.\n")
    time.sleep(2)

    # Choice 1: The Ambush
    i.type_print(f"\n[ Status: HP {hp} | Supplies: {supplies} ]")
    c1 = input(" A massive, barnacle-crusted tentacle comes crashing straight down toward your boat!\n 1. Row hard to the side (Dodge)\n 2. Brace against the hull (Take the impact)\n> ")

    if c1 == "1":
        i.type_print("\n🛶 You throw your weight into the oars, narrowly slipping out of the impact zone as water drenches you!")
    else:
        hp -= 35
        i.type_print("\n💥 CRASH! The tentacle smashes the side of your skiff. Wood splinters fly everywhere! (-35 HP)")
        time.sleep(2.5)

    if hp <= 0:
        i.type_print("\n💀 DEFEAT. Your boat shatters into kindling, and you sink into the freezing, dark depths.")
        import sys
        if '__main__' in sys.modules and hasattr(sys.modules['__main__'], 'end'):
            sys.modules['__main__'].end()
        else:
            sys.exit()


    # Choice 2: The Tactical Pivot
    i.type_print(f"\n[ Status: HP {hp} | Supplies: {supplies} ]")
    i.type_print("The splash leaves you completely blinded by freezing lake water. The beast prepares another strike.")
    c2 = input(" You have no magic. You must rely on your survival gear! What do you grab?\n 1. Flare Gun (Blind the monster's giant eye)\n 2. Oil Lantern (Throw it into the water to create a fire wall)\n> ")

    if c2 == "1":
        i.type_print("\n👁️ BANG! The blinding red flare illuminates the fog and strikes the Kraken's eye! It shrieks in agony.")
        advantage = True
    else:
        i.type_print("\n🔥 You smash the lantern over the water. A thin layer of fire flares up, keeping the tentacles back!")
        advantage = False
        time.sleep(2.5)

    # Choice 3: The Climax
    i.type_print(f"\n[ Status: HP {hp} | Supplies: {supplies} ]")
    i.type_print("The enraged Kraken opens its massive, razor-beaked maw to swallow your boat whole!")

    if advantage:
        i.type_print("Because it is still blinded by the flare, it misses its mark slightly, leaving its open throat exposed!")
        c3 = input("\n Strike now!\n 1. Explosive Harpoon (Fire your single heavy hunting spear)\n 2. Keg of Gunpowder (Light the fuse and drop it right into its mouth)\n> ")
        # Advantage choices guarantee a kill as long as you survive the previous rounds
        if c3 == "1":
            i.type_print("\n💥 SHA-THUNK! Your heavy harpoon pierces deep into its throat, severing its central nerve cord!")
        else:
            i.type_print("\n💥 BOOM! The powder keg detonates deep inside its maw, sending a shockwave through the water!")
        i.type_print("\n🏆 VICTORY. The colossal beast sinks back into the depths. You row back to shore, breathless but alive.")

    else:
        i.type_print("The beast is fully focused and closing in too fast to escape!")
        c3 = input("\n Desperate measures!\n 1. Throw Harpoon (Aim for its beak)\n 2. Light Gunpowder (Try to blow its tentacles back - Requires 2 Supplies to prep fast enough)\n> ")
        
        if c3 == "2" and supplies >= 2:
            i.type_print("\n💥 BOOM! You rapidly secure the fuses and detonate the black powder! The blast forces the Kraken to retreat.")
            i.type_print("\n🏆 VICTORY. Severely wounded but victorious, you slowly row your battered boat back to the safety of the docks.")
        elif c3 == "1" and random.random() > 0.5: # 50% chance survival without setup
            i.type_print("\n🎯 Pure luck! Your desperate harpoon throw strikes a vital nerve! The beast retreats into the depths.")
            i.type_print("\n🏆 VICTORY. You survive by the absolute skin of your teeth.")
        else:
            i.type_print("\n❌ Your desperate defense fails! You lack the prep time or precision to stop the momentum of the beast.")
            time.sleep(1.5)
            i.type_print("\n🐙 The massive maw snaps shut around your skiff, dragging you down into the bottomless abyss.")
            i.type_print("💀 DEFEAT. You became just another legend of Blackwater Lake.")
            import sys
            if '__main__' in sys.modules and hasattr(sys.modules['__main__'], 'end'):
                sys.modules['__main__'].end()
            else:
                sys.exit()


import time

def run_battle(player, enemy, emoji_p, emoji_e, c):
    hp, mp, advantage = 100, 60, False
    
    i.type_print(f"\n{emoji_p} THE FINAL TRIAL: {player.upper()} VS {enemy.upper()} {emoji_e}")
    time.sleep(1)

    # Choice 1
    i.type_print(f"\n[ Status: HP {hp} | MP {mp} ]\nThe enemy launches a massive {c['atk1']}!")
    if input(f" [1] {c['c1_1']}\n [2] {c['c1_2']}\n> ") == "2":
        if mp >= 40:
            mp -= 40
            i.type_print(f"\n{c['c1_r2']} (-20 MP)")
        else:
            hp -= 40
            i.type_print(f"\n❌ Out of MP! You take the full blast! (-40 HP)")
    else:
        i.type_print(f"\n{c['c1_r1']}")
    
    if hp <= 0:
        i.type_print(f"💀 DEFEAT. Your {player} magic was completely frozen out.")
        import sys
        if '__main__' in sys.modules and hasattr(sys.modules['__main__'], 'end'):
            sys.modules['__main__'].end()
        else:
            sys.exit()


    # Choice 2
    i.type_print(f"\n[ Status: HP {hp} | MP {mp} ]\nA thick mist blankets the arena.")
    if input(f" [1] {c['c2_1']}\n [2] {c['c2_2']}\n> ") == "1":
        i.type_print(f"\n{c['c2_r1']}"); advantage = True
    else:
        mp = min(100, mp + 40)
        i.type_print(f"\n{c['c2_r2']} (+40 MP)")

    # Choice 3
    i.type_print(f"\n[ Status: HP {hp} | MP {mp} ]\nThe enemy hyper-charges their ultimate {c['atk3']}!")
    if advantage:
        i.type_print("Your tracking exposed them before their shield could form!")
        ch3 = input(f" [1] {c['c3_a1']}\n [2] {c['c3_a2']}\n> ")
        if mp >= 60:
            i.type_print(f"\n{c['w1'] if ch3 == '1' else c['w2']}")
            i.type_print(f"🏆 VICTORY. The battlefield yields to your {player} domain.")
        else:
            i.type_print(f"💀 DEFEAT. You ran completely empty. The enemy's storm swallows you.")
            import sys
            if '__main__' in sys.modules and hasattr(sys.modules['__main__'], 'end'):
                sys.modules['__main__'].end()
            else:
                sys.exit()

    else:
        i.type_print("They managed to raise a solid elemental barrier!")
        ch3 = input(f" [1] {c['c3_d1']}\n [2] {c['c3_d2']}\n> ")
        if mp >= 30:
            i.type_print(f"\n{c['w1'] if ch3 == '1' else c['w2']} (-30 MP)")
            i.type_print(f"🏆 VICTORY. The battlefield yields to your {player} domain.")
        else:
            i.type_print(f"\n❌ Spell fizzled! You lack the 30 MP needed to break the shield!\n{c['lose']}")
            i.type_print(f"💀 DEFEAT. Your life force is snuffed out.")
            import sys
            if '__main__' in sys.modules and hasattr(sys.modules['__main__'], 'end'):
                sys.modules['__main__'].end()
            else:
                sys.exit()

# --- BATTLE DATA PACKETS ---
battles = {
    "3": {"p": "Ice", "e": "Flame", "ep": "❄️", "ee": "🔥", "c": {
        "atk1": "Fire Wave", "c1_1": "Glacial Slide (Dodge)", "c1_2": "Frost Wall (Block - 40 MP)",
        "c1_r1": "🏃 You skate forward on ice, slipping under the wave!", "c1_r2": "❄️ A black ice wall erupts, deadening the flames.",
        "c2_1": "Hailstone Hail (Track)", "c2_2": "Absolute Zero (Recover 40 MP)",
        "c2_r1": "👁️ Ice shards rattle off their armor, marking their location!", "c2_r2": "🧘 You chill your core to gather energy.",
        "atk3": "Supernova", "c3_a1": "Absolute Zero Coffin", "c3_a2": "Blizzard Lance",
        "c3_d1": "Flash Freeze Shield Burst", "c3_d2": "Comet Fall",
        "w1": "🧊 They freeze solid instantly, trapping their inner fire!", "w2": "☄️ A huge glacier falls, burying the fire!",
        "lose": "🔥 The Supernova hits! The arena melts to running slag."
    }},
    "2": {"p": "Tree", "e": "Lightning", "ep": "🌿", "ee": "⚡", "c": {
        "atk1": "Chain Lightning", "c1_1": "Root Anchor (Ground energy)", "c1_2": "Bramble Wall (Block - 40 MP)",
        "c1_r1": "🌱 You anchor into the earth! The voltage safe-grounds into dirt.", "c1_r2": "🪵 Wet wood blocks and grounds the electrical flow.",
        "c2_1": "Spore Cloud (Track)", "c2_2": "Photosynthesis (Recover 40 MP)",
        "c2_r1": "👁️ Tracking spores highlight their electrical charge!", "c2_r2": "🧘 Your leaves absorb the surrounding heat energy.",
        "atk3": "Thunderstorm", "c3_a1": "Wrath of the Forest", "c3_a2": "Thornhorn Piercer",
        "c3_d1": "Moss Overgrowth (Short-circuit)", "c3_d2": "Ironwood Smash",
        "w1": "💥 Vines snap shut, choking out their electricity!", "w2": "Pine heavy trunks crush their aura!",
        "lose": "⚡ Lightning rains down, turning your grove to ash."
    }},
    "1": {"p": "Flame", "e": "Ice", "ep": "🔥", "ee": "❄️", "c": {
        "atk1": "Blizzard Storm", "c1_1": "Blistering Dash (Dodge)", "c1_2": "Ignis Wall (Block - 40 MP)",
        "c1_r1": "🏃 You sprint directly beneath the ice spears!", "c1_r2": "🔥 Fire wall evaporates the snow to steam instantly.",
        "c2_1": "Heatwave Pulse (Track)", "c2_2": "Charge Mana (Recover 40 MP)",
        "c2_r1": "👁️ A pulse of heat ripples out, revealing their position!", "c2_r2": "🧘 You breathe in the hot steam to reload energy.",
        "atk3": "Glacial Judgment", "c3_a1": "Infernal Overdrive", "c3_a2": "Pyroclastic Fissure",
        "c3_d1": "Volcanic Shatter", "c3_d2": "Overheat Barrier",
        "w1": "💥 A blinding solar beam vaporizes their defense!", "w2": "☄️ Magma swallows the Archmage, leaving only ash.",
        "lose": "❄️ The air reaches absolute zero. Your core shatters."
    }}
}
