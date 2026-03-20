import os, time
import settings
import story.TerminalEffects as TerminalEffects
from PrimaryUI import PrimaryUI  # Add this import



class MiamiStory:
    def __init__(self):
        """
        Initialize the new york story.
        """
        self.terminalEffects = TerminalEffects

    def part1(self, ui: PrimaryUI):
        """
        Tells the goal when going to Miami first.
        """
        if settings.testing:
            ui.add_goal("Steal a car and head towards New York.")  # Add goal dynamically
            return  # Skip story in testing mode
        os.system("cls" if os.name == "nt" else "clear")
        # size = os.get_terminal_size().columns
        self.terminalEffects.current_column = 1
        time.sleep(1)

        # Miami Story
        story = (
            "You heard about the zombie outbreak over the news. Because of public transportation being "
            "shut down you are stranded in your family's home. Luckily your family was able to contact you just before "
            "all communication was shut down. They told you their location and that they were safe. You begin to formulate "
            "a plan to get to New York. Your family owns a plane there that you plan on flying across the country to California, "
            "but you don't have a car so you must fight your way to the car dealership to steal one."
        )

        self.terminalEffects.typing(story, False)

        # clear after 2.5 seconds
        time.sleep(2.5)
        os.system("cls" if os.name == "nt" else "clear")

        # Print Goal
        goal = "$New Goal: Steal a car and head towards New York@.\n\n"
        self.terminalEffects.typing(goal, False)
        ui.add_goal("Steal a car and head towards New York.")  # Add goal dynamically
        time.sleep(1)
        os.system("cls" if os.name == "nt" else "clear")

    def part2(self, ui: PrimaryUI):
        if settings.testing:
            ui.add_goal("Acquire a boat and head to New York.")  # Add goal dynamically
            return  # Skip story in testing mode
        os.system("cls" if os.name == "nt" else "clear")
        # CHANGE
        story = (
            "There is only enough fuel to get you to Atlanta. "
            "You take the car anyways and hope for the best. Just before your "
            "fuel runs out you make it to Atlanta, but even "
            "if you steal another car there won't be enough "
            "fuel to travel all the way up the East Coast. "
            "Instead you choose to travel along the coast by boat."
            "You must fight your way to the ports and scavenge for fuel"
            " from the empty boats, then take one to New York."
        )

        self.terminalEffects.typing(story, False)

        # clear after 2.5 seconds
        time.sleep(2.5)
        os.system("cls" if os.name == "nt" else "clear")

        # Print Goal
        goal = "$New Goal: Acquire a boat and head to New York@.\n\n"
        self.terminalEffects.typing(goal, False)
        ui.add_goal("Acquire a boat and head to New York.")  # Add goal dynamically
        time.sleep(1)
        os.system("cls" if os.name == "nt" else "clear")

    def part3(self, ui: PrimaryUI):
        if settings.testing:
            ui.add_goal("Reunite with your family.")  # Add goal dynamically
            return  # Skip story in testing mode
        os.system("cls" if os.name == "nt" else "clear")
        # CHANGE
        story = (
            "Finally in New York, you have to "
            "travel by foot to get to JFK. It is a long "
            "and challenging journey but eventually you "
            "get there. Once you reach JFK, you steal enough "
            "jet fuel to get you to California. Finally you "
            "reunite with your family."
        )

        self.terminalEffects.typing(story, False)

        ui.add_goal("Reunite with your family.")  # Add goal dynamically
        time.sleep(1)
        os.system("cls" if os.name == "nt" else "clear")
