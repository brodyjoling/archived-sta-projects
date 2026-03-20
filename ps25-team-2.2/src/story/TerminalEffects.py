import os, time, sys
from rich.console import Console
from rich.style import Style
import settings

style = Style(color="white")
name = ""
location = ""
console = Console()
input_style = Style(color="red", bold=True)
default_style = Style(color="white")
green_style = Style(color="green", bold=True)
size = os.get_terminal_size().columns
current_column = 1


def typing(s: str, choice: bool = False):
    """
    Used to print out strings character by character with special formatting.

    Args:
        s (str): The string to be printed.
        choice (bool): Signifies if the text is part of a prompt
    """
    global current_column
    if settings.testing:
        return  # Skip dialogue in testing mode

    style = Style(color="white")
    for x in range(len(s)):
        if s[x] == "!":
            style = input_style
            if choice:
                current_column -= len(s[x + 1 :])
        elif s[x] == "@":
            style = default_style
        elif s[x] == "$":
            style = green_style
        else:
            current_column += 1
            if s[x] == " ":
                index = s[x + 1 :].find(" ") + len(s[:x]) + 1
                if len(s[x:index]) + current_column > size:
                    console.print()
                    current_column = 1
                    x += 1
                    continue
            if s[x] == "," or s[x] == ".":
                console.print(s[x], style=style, end="")
                time.sleep(0.2)
            else:
                console.print(s[x], style=style, end="")
                time.sleep(0.03)


def backup(i: int):
    """
    Used to move the terminal cursor back i-lines and to the right.

    Args:
        i (int): The number of lines to move up.
    """
    sys.stdout.write("\033[1A") if i == 0 else sys.stdout.write(f"\033[{i}C\033[1A")
    sys.stdout.flush()


def set_current_columns(value: int):
    global current_column
    current_column = value
