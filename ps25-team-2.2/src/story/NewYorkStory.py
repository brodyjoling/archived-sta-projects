import os, time

from rich import _console

import settings
from PrimaryUI import PrimaryUI
from rich.console import Console
import story.TerminalEffects as TerminalEffects


class NewYorkStory:
    def __init__(self):
        """
        Initialize the new york story.
        """
        self.terminalEffects = TerminalEffects

    def part1(self, ui: PrimaryUI):
        """
        Tells the goal when going to New York first.
        """
        if settings.testing:
            ui.add_goal("Acquire a boat.")  # Add goal dynamically
            return  # Skip story in testing mode
        os.system("cls" if os.name == "nt" else "clear")
        # size = os.get_terminal_size().columns
        self.terminalEffects.current_column = 1
        time.sleep(1)

        # New York story
        story = (
            "You heard about the zombie outbreak over the news. Because of public transportation being "
            "shut down you are stranded in your family's home. Luckily your family was able to contact you just before "
            "all communication was shut down. They told you their location and that they were safe. You spend a few"
            " days planning how you can leave New York and reunite with your family. You come to the decision "
            "that the best way to get out of New York is by boat and traveling along the east coast. "
        )

        self.terminalEffects.typing(story, False)

        # clear after 2.5 seconds
        time.sleep(2.5)
        os.system("cls" if os.name == "nt" else "clear")

        # Print Goal
        goal = "$New Goal: Acquire a boat@.\n\n"
        self.terminalEffects.typing(goal, False)
        ui.add_goal("Acquire a boat.")  # Add goal dynamically
        time.sleep(1)

        os.system("cls" if os.name == "nt" else "clear")

    def part2(self, ui: PrimaryUI):
        if settings.testing:
            ui.add_goal("Steal a car in Atlanta Georgia.")  # Add goal dynamically
            return  # Skip story in testing mode
        os.system("cls" if os.name == "nt" else "clear")
        # this will be told after you find a boat
        story = (
            "After you fought your way from your home to get a boat, You realize there is only "
            "enough fuel to make it to Georgia. You will either have to find more fuel or find another way"
            " to California. When you arrive in Atlanta Georgia, you are immediately overrun by zombies. You "
            "escape but the zombies destroyed your boat. In desperation, you decide to fight your way to a car "
            "dealership in Atlanta. From there you plan on driving to Miami Florida where you will then "
            "take another boat around Mexico to get to California."
        )
        self.terminalEffects.typing(story, False)

        # clear after 2.5 seconds
        time.sleep(2.5)
        os.system("cls" if os.name == "nt" else "clear")

        # Print Goal
        goal = "$New Goal: Steal a car in Atlanta Georgia@.\n\n"
        self.terminalEffects.typing(goal, False)
        ui.add_goal("Steal a car in Atlanta Georgia.")  # Add goal dynamically
        time.sleep(1)

        os.system("cls" if os.name == "nt" else "clear")

    def part3(self, ui: PrimaryUI):
        if settings.testing:
            ui.add_goal("Reunite with your family.")  # Add goal dynamically
            return  # Skip story in testing mode
        os.system("cls" if os.name == "nt" else "clear")

        story = (
            "You made it to Miami. Now you must scavenge for fuel for a boat, and fight your way "
            "to the docks. After a long journey, you have finally reunited with your family ready to face the rest of the apocalypse together. "
        )
        self.terminalEffects.typing(story, False)
        ui.add_goal("Reunite with your family.")  # Add goal dynamically
        time.sleep(1)
        os.system("cls" if os.name == "nt" else "clear")
