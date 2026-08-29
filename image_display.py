import os
import sys
import time
import subprocess
from PIL import Image, ImageEnhance

subprocess.run('color', shell=True)

#-----image processing-----
def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    
    if not relative_path.startswith("Assets"):
        relative_path = os.path.join("Assets", relative_path)
        
    return os.path.join(base_path, relative_path)

assets_folder_path = resource_path("Assets")

images = {}
if os.path.exists(assets_folder_path):
    for filename in os.listdir(assets_folder_path):
        if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.bmp', '.jfif')):
            images[filename] = os.path.join(assets_folder_path, filename)
else:
    print(f"Error: The folder '{assets_folder_path}' could not be found!")

def display_single_image(image_name, target_width=120, label=""):
    try:
        path = resource_path(image_name)
        img = Image.open(path).convert("RGB")
        
        enhancer = ImageEnhance.Sharpness(img)
        img = enhancer.enhance(1.5)
        
        orig_w, orig_h = img.size
        aspect = orig_h / orig_w
        target_height = int(target_width * aspect)
        
        if target_height % 2 != 0:
            target_height += 1
            
        img = img.resize((target_width, target_height), Image.Resampling.NEAREST)
        
        try:
            terminal_columns = os.get_terminal_size().columns
        except Exception:
            terminal_columns = 140

        for y in range(0, target_height, 2):
            line = []
            for x in range(target_width):
                r1, g1, b1 = img.getpixel((x, y))      # Top sub-pixel
                r2, g2, b2 = img.getpixel((x, y + 1))  # Bottom sub-pixel
                line.append(f"\033[38;2;{r1};{g1};{b1}m\033[48;2;{r2};{g2};{b2}m▀")
            
            line_str = "".join(line) + "\033[0m"
            
            remaining_spaces = terminal_columns - target_width
            if remaining_spaces > 0:
                line_str += "\033[48;2;0;0;0m" + (" " * remaining_spaces)
                
            sys.stdout.write(line_str + "\033[0m\033[K\n")
            sys.stdout.flush()
            
        if label:
            print(f"\n{label.center(target_width)}\n")
    except Exception as e:
        print(f"Error displaying single image ({image_name}): {e}")

# --- DISPLAY TWO IMAGES SIDE-BY-SIDE (HIGH-RES HALF-BLOCK METHOD) ---
def display_side_by_side(img1_name, img2_name, target_width=75, gap_size=6, label1="", label2=""):
    try:
        img1 = Image.open(resource_path(img1_name)).convert("RGB")
        img2 = Image.open(resource_path(img2_name)).convert("RGB")
        
        enhancer1 = ImageEnhance.Sharpness(img1)
        img1 = enhancer1.enhance(1.5)
        enhancer2 = ImageEnhance.Sharpness(img2)
        img2 = enhancer2.enhance(1.5)
        
        w1, h1 = img1.size
        aspect1 = h1 / w1
        target_height = int(target_width * aspect1)
        
        if target_height % 2 != 0:
            target_height += 1
            
        img1 = img1.resize((target_width, target_height), Image.Resampling.NEAREST)
        img2 = img2.resize((target_width, target_height), Image.Resampling.NEAREST)
        
        gap_spaces = " " * gap_size
        
        try:
            terminal_columns = os.get_terminal_size().columns
        except Exception:
            terminal_columns = 160

        total_printed_width = (target_width * 2) + gap_size

        for y in range(0, target_height, 2):
            row_pixels = []
            
            for x in range(target_width):
                r1, g1, b1 = img1.getpixel((x, y))
                r2, g2, b2 = img1.getpixel((x, y + 1))
                row_pixels.append(f"\033[38;2;{r1};{g1};{b1}m\033[48;2;{r2};{g2};{b2}m▀")
            
            row_pixels.append("\033[48;2;0;0;0m" + gap_spaces)
            
            for x in range(target_width):
                r1, g1, b1 = img2.getpixel((x, y))
                r2, g2, b2 = img2.getpixel((x, y + 1))
                row_pixels.append(f"\033[38;2;{r1};{g1};{b1}m\033[48;2;{r2};{g2};{b2}m▀")
            
            line_str = "".join(row_pixels) + "\033[0m"
            
            remaining_spaces = terminal_columns - total_printed_width
            if remaining_spaces > 0:
                line_str += "\033[48;2;0;0;0m" + (" " * remaining_spaces)
                
            sys.stdout.write(line_str + "\033[0m\033[K\n")
            sys.stdout.flush()
            
        print(f"\n{label1.center(target_width)}{gap_spaces}{label2.center(target_width)}\n")
    except Exception as e:
        print(f"Error displaying side-by-side images ({img1_name} & {img2_name}): {e}")

#-----clearing screen-------
def clear_screen():
    try:
        if os.name == 'nt':
            subprocess.run(['cls'], shell=True)
        else:
            subprocess.run(['clear'])
    except Exception as e:
        print("\n" * 100)

#------typing effect with color support-----
def type_print(text, speed=0.03, color=None, fast=False):
    color_codes = {
        "red": "\033[31;1m",
        "green": "\033[32;1m",
        "yellow": "\033[33;1m",
        "blue": "\033[34;1m",
        "magenta": "\033[35;1m",
        "cyan": "\033[36;1m",
        "gold": "\033[38;5;220;1m",
        "grey": "\033[37m",
        "white": "\033[37;1m"
    }

    keyword_colors = {
        "KRAKEN": color_codes["red"],
        "FLAME": color_codes["red"],
        "BOSS": color_codes["magenta"],
        "DEFEAT": color_codes["red"],
        "GAME OVER": color_codes["red"],
        "CAVE": color_codes["cyan"],
        "ICE": color_codes["cyan"],
        "FOREST": color_codes["green"],
        "GRASSLAND": color_codes["green"],
        "TREASURE ROOM": color_codes["gold"],
        "GOLDEN": color_codes["gold"],
        "VICTORY": color_codes["gold"],
        "CONGRATULATIONS": color_codes["gold"]
    }

    base_color = "\033[0m"
    if color and color.lower() in color_codes:
        base_color = color_codes[color.lower()]
        
    current_color = base_color
    sys.stdout.write(current_color)
    sys.stdout.flush()

    i = 0
    while i < len(text):
        if text[i] == '[':
            close_idx = text.find(']', i)
            if close_idx != -1:
                tag = text[i+1:close_idx].lower()
                if tag in color_codes:
                    current_color = color_codes[tag]
                    sys.stdout.write(current_color)
                    sys.stdout.flush()
                    i = close_idx + 1
                    continue
                elif tag == "reset":
                    current_color = base_color
                    sys.stdout.write("\033[0m" + current_color)
                    sys.stdout.flush()
                    i = close_idx + 1
                    continue

        matched_keyword = False
        for word, color_code in keyword_colors.items():
            if text[i:].upper().startswith(word):
                sys.stdout.write(color_code)
                word_length = len(word)
                for j in range(word_length):
                    sys.stdout.write(text[i + j])
                    sys.stdout.flush()
                    if not fast:
                        time.sleep(speed)
                sys.stdout.write("\033[0m" + current_color)
                sys.stdout.flush()
                i += word_length
                matched_keyword = True
                break
        
        if matched_keyword:
            continue

        sys.stdout.write(text[i])
        sys.stdout.flush()
        if not fast:
            time.sleep(speed)
        i += 1

    sys.stdout.write("\033[0m\n")
    sys.stdout.flush()
