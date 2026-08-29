import sys
import os
import time

if os.name == 'nt':
    try:
        import ctypes
        hWnd = ctypes.windll.kernel32.GetConsoleWindow()
        if hWnd:
            # 3 is the Windows OS kernel constant for SW_MAXIMIZE
            ctypes.windll.user32.ShowWindow(hWnd, 3)
    except Exception:
        pass

import dawn as d
import image_display as i

def loading_bar_animation():
    i.clear_screen()
    i.type_print("[cyan]Loading Game Assets...[reset]\n")
    
    total_steps = 20
    for step in range(total_steps + 1):
        percent = int((step / total_steps) * 100)
        filled_length = step
        empty_length = total_steps - step
        bar = "█" * filled_length + "░" * empty_length
        
        sys.stdout.write(f"\r\033[38;5;220;1m[{bar}] {percent}% Complete\033[0m")
        sys.stdout.flush()
        time.sleep(0.1)
    
    print("\n\n\033[32;1m✓ Assets loaded successfully!\033[0m")
    time.sleep(0.8)

playing = True

def print_menu_banner():
    title_art = r"""[gold]   _________________________________________________________________________ 
 //                                                                         \\ 

|  _______ ______    _______  _______  _______ _  _   _ ______    ________   |
|  |__   __|  __  \  |  ____||  ___  ||  _____|| |   | |  __  \  |  _____| | 
|     | |  | |__|  || | ____  | |___| || |_____ | |   | | |__|  || | ____    |
|     | |  |  __  / | | ____| |  ___  ||_____  || |   | |  __  / | | ____|   |
|     | |  | |  \ \  | |____ | |   | | _____| || |___| | |  \ \  | |_____  |
|     |_|  |_|   \_\ |______||_|   |_||_______||_______|_|   \_\ |_______| | 
|                                                                            |
|                 _     _ _     _ _   _   __ ___ _ _                         |
|                 | |   | | |   | |  | \  | |__   __|                        |
|                 | |___| | |   | |  |  \ | |  | |                           |
|                 |  ___  | |   | |  | | \  |  | |                           |
|                 | |   | | |___| |  | |  \    | |                           |
|                 |_|   |_|\______\_|_|   \|  |_|                            |
 \_________________________________________________________________________// [reset]"""
    
    i.type_print(title_art, fast=True)

def print_instructions():
    i.type_print("[cyan]==================== HOW TO PLAY ====================[reset]", fast=True)
    i.type_print("[white]• Goal:[reset] Navigate dangerous environments to find the Golden Treasure.")
    i.type_print("[white]• Controls:[reset] Type keyword commands matching the choices offered.")
    i.type_print("[white]• Tags:[reset] Text in brackets like [red][red][reset] indicate severe danger elements.")
    i.type_print("[white]• Tip:[reset] Automated words like KRAKEN or BOSS alter combat metrics.")
    i.type_print("[cyan]======================================================[reset]\n", fast=True)

def show_credits():
    i.clear_screen()
    i.type_print("[magenta]=================== GAME CREDITS ===================[reset]", fast=True)
    i.type_print("• Lead Developer: SASWATA PATRA")
    i.type_print("• Graphics Engine: PIL Half-Block Method")
    i.type_print("• Sound Design: Pure Silence & Terminal Beeps")
    i.type_print("[magenta]====================================================[reset]", fast=True)
    input("\nPress Enter to return to Main Menu...")
    start()

def start():
    global playing
    while True:
        i.clear_screen()
            
        # 1. Title Visual Splash Screen Layout
        i.display_single_image("Treasure Hunt.jfif", label="SURVIVAL RPG")
        print_menu_banner()
        
        # 2. Main Interface Options
        i.type_print("📜 [cyan]MAIN INTERFACE MENU[reset]")
        i.type_print(" [1] START NEW JOURNEY")
        i.type_print(" [2] GAME INSTRUCTIONS")
        i.type_print(" [3] VIEW CREDITS")
        i.type_print(" [4] QUIT GAME\n")
        
        choice = input("Select an option (1-4): ").strip()
        
        if choice == "1":
            loading_bar_animation()
            i.clear_screen()
            i.type_print("[green]Initializing environment engines... Your journey starts now.[reset]\n")
            input("Press Enter to begin...")
            d.crossroad()
            break
        elif choice == "2":
            i.clear_screen()
            print_instructions()
            input("Press Enter to return to Main Menu...")
        elif choice == "3":
            show_credits()
        elif choice == "4":
            i.type_print("\n[cyan]Thanks for playing! Good Bye..[reset]\n")
            sys.exit()
        else:
            i.type_print("[red]Invalid choice option selected.[reset]")
            time.sleep(1)

def end():
    global playing
    while playing:
        i.type_print("\nDo you want to play again?\n")
        restart = input("Type Y or N\n").strip().lower()
        if restart != "y":
            playing = False
            i.type_print("[cyan]Thanks for playing! Good Bye..\n")
            input("Press Enter to close the window")
            sys.exit()
        else:
            start()

if __name__ == "__main__":
    start()
