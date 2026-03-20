# Python Standard Library
import os

import sys
import threading
import time
from dataclasses import dataclass
from typing import Callable

from settings import testing  # Import testing flag

from rich.console import Console, Group

from keyboard import on_press, unhook

from rich.panel import Panel
from rich.align import Align
from rich.layout import Layout
from rich.live import Live
from rich.padding import Padding
from rich.text import Text
from art import text2art # type: ignore
from story.IntroStory import IntroStory


class Menu:
    """
    The Menu class handles the main menu functionality, including navigation,
    selection, and interaction with the game's story and settings.
    """

    def __init__(self):
        """
        Initializes the Menu class with default values and configurations.
        """
        self.running = True
        self.live: Live | None = None
        self.s_switch = False
        self.name = ""
        self.hook_id = None
        self.console = Console()
        self.introStory = IntroStory()
        self.threadingEvent = threading.Event()
        self.selections = [
            Menu.Selection("Continue", style="gray6", disabled=True),
            Menu.Selection("New Game", tied_func=self.start_story),
            Menu.Selection("Settings", "blue1"),
            Menu.Selection("Exit", "red1", tied_func=self.exit),
        ]
        for s in self.selections:
            if not s.disabled:
                s.selected = True
                break

    def start_story(self):
        """
        Starts the game's story by invoking the IntroStory class.
        """
        unhook(self.hook_id) # type: ignore
        self.introStory.story()

    def welcome(self):
        """
        Displays a welcome message unless in testing mode.
        """
        if testing:
            return
        os.system("cls" if os.name == "nt" else "clear")
        time.sleep(0.5)
        self.console.print(
            "\n",
            Align.center(
                Panel.fit(
                    "         Courtesy of BBM",
                    title="[red]Welcome to (generic zombie game)",
                    subtitle=f"[dim]{chr(169)} ALL RIGHTS RESERVED",
                )
            ),
            "\n",
        )
        time.sleep(2.5)
        os.system("cls" if os.name == "nt" else "clear")
        time.sleep(0.5)

    @dataclass
    class Selection:
        """
        Represents a menu selection with its properties and behavior.

        Attributes:
        name (str): The name of the selection.
        style (str): The style of the selection text.
        tied_func (Callable[[], None] | None): The function tied to the selection.
        selected (bool): Whether the selection is currently selected.
        disabled (bool): Whether the selection is disabled.
        """

        name: str
        style: str = "yellow1"
        tied_func: Callable[[], None] | None = None
        selected: bool = False
        disabled: bool = False

        def call(self):
            """
            Calls the tied function if it exists.
            """
            if self.tied_func is not None:
                self.tied_func()

    def display_main_menu(self) -> Layout:
        """
        Constructs the main menu layout for the player.

        Returns:
        Layout: The main menu layout.
        """
        main_menu = Layout()
        main_menu.split_column(
            Layout(name="header", ratio=1), Layout(name="footer", ratio=1)
        )
        main_menu["header"].update(
            Padding(
                Text(
                    text2art("(generic zombie game)", font="tarty1"),
                    justify="center",
                    style="dark_orange",
                ),
                pad=(1, 0, 1, 0),
            )
        )
        s_texts: list[Text] = []
        for s in self.selections:
            s_texts.append(
                Text(
                    text=("> " if s.selected else "") + s.name,
                    style=s.style,
                    justify="center",
                )
            )
        main_menu["footer"].update(
            Align(
                Panel(Group(*s_texts), expand=True, height=10, width=20),
                align="center",
            )
        )
        return main_menu

    def menu_loop(self):
        """
        Runs the main menu loop, handling live updates and user input.
        """
        self.welcome()
        self.hook_id = on_press(self.key_press, suppress=True)
        with Live(
            self.display_main_menu(), refresh_per_second=20, transient=True
        ) as live:
            self.live = live
            while self.running:
                live.update(self.display_main_menu())
                time.sleep(0.1)
        self.live.stop()
        self.selections[self.get_curr_sel()].call()

    def exit(self):
        """
        Exits the game and clears the terminal.
        """
        os.system("cls" if os.name == "nt" else "clear")
        sys.exit()

    def get_curr_sel(self) -> int:
        """
        Retrieves the index of the currently selected menu option.

        Returns:
        int: The index of the currently selected menu option.
        """
        for index in range(len(self.selections)):
            s: Menu.Selection = self.selections[index]
            if s.selected:
                return index
        return -1

    def key_press(self, key):
        """
        Handles keyboard events for menu navigation.

        Args:
        key: The keyboard event containing key name and other information.
        """
        if key.name == "w" or key.name == "s":
            self.select_next(key.name)
        elif key.name == "up" or key.name == "down":
            self.select_next("w" if key.name == "up" else "s")
        elif key.name == "enter":
            self.running = False
        elif key.name == "esc":
            unhook(self.hook_id) # type: ignore

    def select_next(self, direction: str):
        """
        Updates the currently selected menu option based on the direction.

        Args:
        direction (str): The direction to move ("w" for up, "s" for down).
        """
        prev_sel = self.get_curr_sel()
        if direction == "w":
            for index in range(prev_sel - 1, -1, -1):
                s = self.selections[index]
                if not s.disabled:
                    self.selections[prev_sel].selected = False
                    s.selected = True
                    return
            for index in range(len(self.selections) - 1, prev_sel, -1):
                s = self.selections[index]
                if not s.disabled:
                    self.selections[prev_sel].selected = False
                    s.selected = True
                    return
        elif direction == "s":
            for index in range(prev_sel + 1, len(self.selections)):
                s = self.selections[index]
                if not s.disabled:
                    self.selections[prev_sel].selected = False
                    s.selected = True
                    return
            for index in range(0, prev_sel):
                s = self.selections[index]
                if not s.disabled:
                    self.selections[prev_sel].selected = False
                    s.selected = True
                    return
