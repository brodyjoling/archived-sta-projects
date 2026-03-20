import os
import time
from characters.Player import Player, current_player
from rich.console import Console
from PrimaryUI import PrimaryUI
from story.NewYorkStory import NewYorkStory
from story.AtlantaStory import AtlantaStory
from story.MiamiStory import MiamiStory
import story.TerminalEffects as TerminalEffects
from rich.prompt import Prompt
from settings import testing  # Import testing flag


class IntroStory:
    def __init__(self):
        """
        Initialize the new york story.
        """
        self.terminalEffects = TerminalEffects

    def story(self):
        """
        Tells the introduction story while taking various input from the user
        """
        if testing:
            return  # Skip introduction story in testing mode
        global current_player
        os.system("cls" if os.name == "nt" else "clear")
        # self.size = os.get_terminal_size().columns
        # print(self.size)
        self.terminalEffects.current_column = 1
        time.sleep(0.5)

        # Choice 1 location
        intro = "Life was going great. You had just started your internship close by !in the city of"
        self.terminalEffects.typing(intro, True)
        self.terminalEffects.location = Prompt.ask(
            choices=["New York", "Atlanta", "Miami"]
        )

        index = intro.find("!")
        self.terminalEffects.backup(len(intro[:index]))

        # Story
        story = (
            f"@in the city of !{self.terminalEffects.location}@. While you were making $bank@, "
            "your family went off to enjoy some time in California. It was 2 days before "
            "their flight back when the news of a virus threatening the masses caused a "
            "world-wide panic. It's now been 2 months. All transportation "
            "has been shut down, leaving you and your family separated."
        )
        self.terminalEffects.typing(story)

        # Choice 2 name
        self.terminalEffects.current_column = 1
        intro = "\n\n!Your name is "
        self.terminalEffects.typing(intro, True)
        self.name = Prompt.ask()
        current_player = Player(self.name)
        self.terminalEffects.backup(0)

        # Story
        story = (
            f"Your name is !{self.name}@. You just want to find your "
            "family. With all the safe houses popping up nearby, there must be one in California."
        )
        self.terminalEffects.typing(story)
        time.sleep(1)

        # Create the PrimaryUI instance
        storytype = "land"
        if self.terminalEffects.location == "New York":
            storytype = "ocean"
        primary_ui = PrimaryUI(current_player, Console(), storytype)

        # Add goals based on the location
        if self.terminalEffects.location == "New York":
            self.ny = NewYorkStory()
            if not testing:  # Skip story in testing mode
                self.ny.part1(primary_ui)
        elif self.terminalEffects.location == "Atlanta":
            self.at = AtlantaStory()
            if not testing:  # Skip story in testing mode
                self.at.part1(primary_ui)
        else:
            self.mi = MiamiStory()
            if not testing:  # Skip story in testing mode
                self.mi.part1(primary_ui)
        # Start the PrimaryUI loop
        primary_ui.main_loop()
