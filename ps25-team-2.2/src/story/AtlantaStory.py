import os, time

from PrimaryUI import PrimaryUI
import story.TerminalEffects as TerminalEffects
from rich.console import Console
import settings


class AtlantaStory:
    def __init__(self):
        """
        Initialize the new york story.
        """
        self.terminalEffects = TerminalEffects

    def part1(self, ui: PrimaryUI):
        """
        Tells the goal when going to Atlanta first.
        """
        if settings.testing:
            return  # Skip story in testing mode
        os.system("cls" if os.name == "nt" else "clear")
        if settings.testing:
            time.sleep = lambda x: None
        # size = os.get_terminal_size().columns
        self.terminalEffects.current_column = 1
        time.sleep(1)

        # New York story
        story = (
            "You heard about the zombie outbreak over the news. Because of public transportation being "
            "shut down you are stranded in your family's home. Luckily your family was able to contact you just before "
            "all communication was shut down. They told you their location and that they were safe. You decide the best"
            "plan of action is to steal a car from the local car dealership here in Atlanta."
        )

        self.terminalEffects.typing(story, False)

        # clear after 2.5 seconds
        time.sleep(2.5)
        os.system("cls" if os.name == "nt" else "clear")

        # Print Goal
        goal = "$New Goal: Steal a car at the local dealership@.\n\n"
        self.terminalEffects.typing(goal, False)
        ui.add_goal("Steal a car at the local dealership.")  # Add goal dynamically
        time.sleep(1)
        os.system("cls" if os.name == "nt" else "clear")

    def part2(self, ui: PrimaryUI):
        if settings.testing:
            return  # Skip story in testing mode
        os.system("cls" if os.name == "nt" else "clear")

        # this will be told after you find a boat
        story = (
            "You decide to head to New York as your family owns a plane there. As you start heading towards New York,"
            " a major storm turns you around and you end up in Florida. Confused how you got here you realize that you"
            " will have to find another way to New York. You decide that the best course of action is to head to New York by "
            "water. You must your way to the ports, and steal enough fuel to get you to New York by boat."
        )

        self.terminalEffects.typing(story, False)

        # clear after 2.5 seconds
        time.sleep(2.5)
        os.system("cls" if os.name == "nt" else "clear")

        # Print Goal
        goal = "$New Goal: Scavenge for fuel and take a boat to New York@.\n\n"
        self.terminalEffects.typing(goal, False)
        ui.add_goal("Scavenge for fuel and take a boat to New York.")  # Add goal dynamically
        time.sleep(1)
        os.system("cls" if os.name == "nt" else "clear")

    def part3(self, ui: PrimaryUI):
        if settings.testing:
            return  # Skip story in testing mode
        os.system("cls" if os.name == "nt" else "clear")

        story = (
            "Now in New York, you have to fight your way through zombies to get to JFK airport. There you will take your "
            "family's plane. Once there you take the plane California, finally reuniting with your family."
        )

        self.terminalEffects.typing(story, False)

        # clear after 2.5 seconds
        time.sleep(2.5)
        os.system("cls" if os.name == "nt" else "clear")

        # Print Goal
        goal = "$New Goal: Get to JFK airport@.\n\n"
        self.terminalEffects.typing(goal, False)
        ui.add_goal("Get to JFK airport.")  # Add goal dynamically
        time.sleep(1)
        os.system("cls" if os.name == "nt" else "clear")
