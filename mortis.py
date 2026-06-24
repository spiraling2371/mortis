#!/usr/bin/env python3
import time
import math
import os
import sys
import random
import pyfiglet

SPEED = 0.15

PHRASES = [
    "i ate the drywall again",
    "the ceiling is watching me eat",
    "my cat told me to do it",
    "i forgor",
    "wahoo",
    "im normal i promise",
    "what if we kissed in the server room",
    "brainrot activated",
    "i am so cooked",
    "genuine question what is water",
    "the wifi is sentient and it hates me",
    "i put my shoes on the wrong feet on purpose",
    "a little treat",
    "im built different (bad)",
    "help i cant stop",
    "chronically online moment",
    "no thoughts head empty",
    "i am a dog in a trenchcoat",
    "something is very wrong with me",
    "i need an adult",
    "feral behaviour detected",
    "bestie what are you doing",
    "i am not okay and i am thriving",
    "average tuesday",
    "send tweet",
    "it is what it is (its bad)",
    "vibes only no thoughts",
    "i am going to eat the moon",
    "this is fine dot gif",
    "log off and go outside (i cant)",
    "absolute muppet",
    "cor blimey",
    "having a mare",
    "bit of a shambles innit",
    "well thats just brilliant isnt it",
    "cheeky nandos anyone",
    "absolutely gutted",
    "proper mugged off",
    "its grim up north",
    "cup of tea fixes everything",
    "right im off then",
    "can i speak to your manager",
    "mate youre a liability",
    "gone pear shaped",
    "taking the mick",
    "absolute bellend behaviour",
    "sort yourself out",
    "this country i swear",
    "youre having a laugh arent you",
    "faffing about as per usual",
    "dont be a div",
    "mental as owt",
    "its not big and its not clever",
    "youre doing my head in",
    "bit rich coming from you",
    "standard",
    "oh for gods sake",
    "knobhead behaviour",
    "banter but make it sad",
    "cheerio then i suppose",
    "you are not the main character",
    "nobody is coming to save you",
    "your personality is a cry for help",
    "log off",
    "genuinely concerning behaviour",
    "seek help immediately",
    "this is embarrassing for you",
    "you will not be remembered",
    "certified L",
    "the odds were never in your favour",
    "you are so normal (derogatory)",
    "your villain arc is mid",
    "delete your account",
    "youre giving very much failure",
    "not a single person asked",
    "the bar was on the floor and you tripped",
    "youre going to be fine (you are not)",
    "cope harder",
    "stay losing",
    "the worst part is you think its fine",
    "you are down bad",
    "embarrassing and preventable",
    "this could have been avoided",
    "the audacity is staggering",
    "you are so unwell",
    "sit down",
    "no one is impressed",
    "this is a cry for help and i am ignoring it",
    "you tried your best and it shows",
    "move on nothing to see here",
    "dont be a wet wipe",
    "king terry the terrible",
    "rule britannia, britannia rule the world!",
]

COLOURS = [
    "\033[31m",
    "\033[91m",
    "\033[33m",
    "\033[32m",
    "\033[36m",
    "\033[34m",
    "\033[35m",
    "\033[95m",
]

RESET = "\033[0m"
CLEAR = "\033[2J\033[H"

ART = [
"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡶⠶⢦⣄⠀⠀⠀⠀⠀⣴⠟⠛⢧⣠⣶⣿⠻⣆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀",
"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⠁⡟⠦⠌⠛⠉⠉⠉⢹⠇⢠⣶⣼⣷⣞⢙⣧⣿⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀",
"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⣤⠃⠀⠀⠀⠀⠀⠀⢿⠀⠈⢻⡃⠀⢸⡿⡄⠈⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀",
"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣼⠁⠀⠀⠀⠀⠀⠀⠀⠀⠻⠖⠛⠛⠛⢿⡗⢋⣴⠏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀",
"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠛⢻⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀",
"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠲⠾⣷⠆⠀⠤⣄⡀⠀⠀⠀⠀⠀⠀⠀⢀⣤⣠⡀⠀⢺⡟⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀",
"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡤⠟⡤⠀⠀⠛⠃⠀⠀⠀⣶⡆⠀⠀⠈⠛⠀⠀⠀⣺⠓⠟⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀",
"⣼⢧⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⠿⣔⡀⣀⣀⡀⠀⠀⠀⠀⠀⠀⣀⣀⣀⠀⣲⣯⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⠶⡆",
"⢻⡈⠻⣦⣀⣀⣀⣀⣀⠀⠀⠀⠀⣐⠗⠈⠁⠀⠉⠛⢦⡀⢀⡴⠛⠉⠁⠈⠙⠻⣄⠀⠀⣀⣠⣤⣤⣤⣤⡤⠖⠋⣸⠇",
"⡿⠳⣤⣀⡀⠀⠀⠉⠉⠉⠳⢦⣼⠃⠀⠀⠀⠀⠀⠀⠀⠹⠏⠀⠀⠀⠀⠀⠀⠀⠹⣦⡞⠉⠀⠀⠀⠀⠁⢀⣠⠶⢻⡆",
"⠻⣦⣀⠀⠀⠀⡴⠶⢦⡀⠀⠈⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣿⠀⠀⡴⠚⠳⡄⠈⢉⣀⣠⡾⠁",
"⠀⠸⣍⣉⣁⡀⣇⠀⠀⠑⠀⢠⡿⣆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣰⢷⡀⠀⠓⠀⢀⡇⢤⣈⣭⠿⠁⠀",
"⠀⠀⠀⠙⠷⠤⠿⠶⠦⠶⠞⠋⠘⠻⣦⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡼⠃⠈⠻⠦⠴⠖⠻⠶⠶⠛⠁⠀⠀⠀",
"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠻⢦⣄⠀⠀⠀⠀⠀⠀⠀⠀⣠⡴⠛⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀",
"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠛⠲⣄⡀⢀⣄⠶⠋⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀",
"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⠚⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀",
]

def get_terminal_size():
    size = os.get_terminal_size()
    return size.columns, size.lines

def draw(frame, top_text, bottom_text=None):
    cols, lines = get_terminal_size()
    art_height = len(ART)
    art_width = len(ART[0])

    top_lines = top_text.splitlines()
    bottom_lines = bottom_text.splitlines() if bottom_text else []

    total_height = len(top_lines) + art_height + len(bottom_lines) + 2
    start_y = max(0, (lines - total_height) // 2)

    output = CLEAR
    output += "\n" * start_y

    for i, line in enumerate(top_lines):
        colour = COLOURS[(i + frame) % len(COLOURS)]
        padding = " " * max(0, (cols - len(line)) // 2)
        output += padding + colour + line + RESET + "\n"

    output += "\n"

    for i, line in enumerate(ART):
        colour = COLOURS[(i + frame) % len(COLOURS)]
        padding = " " * max(0, (cols - art_width) // 2)
        output += padding + colour + line + RESET + "\n"

    if bottom_lines:
        output += "\n"
        for i, line in enumerate(bottom_lines):
            colour = COLOURS[(i + frame) % len(COLOURS)]
            padding = " " * max(0, (cols - len(line)) // 2)
            output += padding + colour + line + RESET + "\n"

    return output

def main():
    two_lines = "-2" in sys.argv

    top_text = pyfiglet.figlet_format(random.choice(PHRASES), font="small")
    bottom_text = pyfiglet.figlet_format(random.choice(PHRASES), font="small") if two_lines else None

    frame = 0
    while True:
        sys.stdout.write(draw(frame, top_text, bottom_text))
        sys.stdout.flush()
        frame += 1
        time.sleep(SPEED)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.stdout.write(CLEAR)
        sys.stdout.write(RESET)
        sys.stdout.flush()
