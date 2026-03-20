import sys
import time
from threading import Thread

import sshkeyboard
from rich import table, console, layout, live
from src.map.Obstacles import Obstacle
from src.map.Obstacles import Rock, Tree, Grass
from src.map.Room import Room

room = Room("John", "Madden")
cons = console.Console()


# Function to handle keypresses asynchronously
def handle_keypress():
    def keypress(key: str) -> None:
        match key:
            case "w":
                room.move_player((0, 1))
            case "s":
                room.move_player((0, -1))
            case "a":
                room.move_player((-1, 0))
            case "d":
                room.move_player((1, 0))
            case _:
                pass

    sshkeyboard.listen_keyboard(
        keypress, delay_other_chars=0.01, delay_second_char=0.01
    )


# Function to render the live table
def render():
    display = table.Table()
    display.add_column(
        "Visual",
        header_style="bold",
        justify="center",
        vertical="middle",
        style="on dark_green",
    )
    display.add_column(
        "Position", header_style="bold", justify="center", vertical="middle"
    )

    display.add_row(room.render(), str(room.player_location))

    icon_test_str = "Icon Test: "
    classes: list[Obstacle] = [Rock(), Tree(), Grass()]
    for c in classes:
        icon_test_str += c.render()

    display.add_row(icon_test_str, style="bold")
    return display


# Start the keypress listener in a separate thread
keypress_thread = Thread(target=handle_keypress, daemon=True)
keypress_thread.start()

# Use the Live display to show the room status
with live.Live(
    console=cons, renderable=render(), refresh_per_second=20, transient=True
) as live_display:
    while True:
        live_display.update(render())
        time.sleep(0.1)  # Add a delay for the loop
