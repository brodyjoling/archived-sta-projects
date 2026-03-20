from time import sleep
from rich.text import Text
from art.functions import text2art
from keyboard import on_press
from characters.Player import Player
from map.Room import Room
from rich.layout import Layout
from rich.console import Console
from rich.align import Align
from rich.live import Live
from rich.table import Table
from rich.panel import Panel
from inventory.Heal import Heals
from map.Room import Room
from battle.gui import Battle
from random import randint
from inventory.InventoryGUI import InventoryGUI
import os  # Add import for os
from map.Map import Map


class PrimaryUI:
    """
    The PrimaryUI class manages the main user interface for the game, including player movement,
    inventory management, battle interactions, and goal tracking.

    Attributes:
        player (Player): The current player instance.
        console (Console): The active rich console instance.
        in_inventory (bool): Tracks whether the inventory is open.
        inventory_index (int): Tracks the selected inventory item index.
        inventory_gui (InventoryGUI): Manages the inventory GUI.
        room (Room): Represents the current room the player is in.
        player_in_battle (bool): Indicates if the player is in a battle.
        battle_instance (Battle | None): The current battle instance, if any.
        current_goals (list[str]): Tracks the player's current goals.
    """

    def __init__(self, player_instance: Player, console_instance: Console, room_type: str = "land"):
        """
        Initializes the PrimaryUI class.

        Args:
            player_instance (Player): The instance of the current player.
            console_instance (Console): The currently active rich console.
            room_type (str): The type of room to display.
        """
        self.player = player_instance
        self.console = console_instance
        self.in_inventory = False
        self.inventory_index = 0
        self.inventory_gui = InventoryGUI(self.player)
        self.map = Map("Demo Map", "A demo map for testing.")
        self.map.create_demo_map()
        self.room = self.map.current_room  # Set the initial room
        self.player_in_battle = False
        self.battle_instance = None
        self.current_goals = []

    def add_goal(self, goal: str):
        """
        Adds a new goal to the player's current goals.

        Args:
            goal (str): The goal to add.
        """
        self.current_goals.append(goal)

    def remove_goal(self, goal: str):
        """
        Removes a goal from the player's current goals.

        Args:
            goal: The goal to remove.
        """
        if goal in self.current_goals:
            self.current_goals.remove(goal)

    def player_gui(self):
        """
        Constructs and returns the main GUI layout for the player.

        Returns:
            Layout: The constructed layout for the player's interface.
        """
        lay = Layout()
        lay.split_column(Layout(name="upper", ratio=2), Layout(name="lower", ratio=1))
        lay["upper"].split_row(
            Layout(name="playerinfo"),
            Layout(name="map", ratio=3),
            Layout(name="goals", ratio=1),
        )
        player_info = self.player.get_table()
        map = Align.center(self.room.render())
        if self.current_goals:
            goals_text = "\n".join(f"- {goal}" for goal in self.current_goals)
        else:
            goals_text = "No current goals."
        goals_panel = Panel(
            Text(goals_text, style="cyan"),
            title="Goals",
            border_style="magenta",
        )
        lay["upper"]["playerinfo"].update(player_info)
        lay["upper"]["map"].update(map)
        lay["upper"]["goals"].update(goals_panel)
        if self.in_inventory:
            lay["lower"].update(self.inventory_gui.render_inventory())
        else:
            table = Table(expand=True)
            table.add_column("Keybinds", style="cyan", justify="left")
            table.add_column("Room Info", style="magenta", justify="left")
            table.add_row(
                "W/A/S/D: Move\nI: Open Inventory\nEsc: Exit",
                f"Room Name: {self.room.name}\nRoom Type: {self.room.room_type}\nDescription: {self.room.description}\nPaths: {self.room.get_available_paths()}",
            )
            lay["lower"].update(table)
        return lay

    def battle_screen(self):
        """
        Displays the battle screen using the Battle GUI.

        Returns:
            Layout: The layout for the battle screen, or an empty layout if no battle is active.
        """
        if self.battle_instance:
            return self.battle_instance.gui()
        return Layout()

    def keypress(self, key):
        """
        Handles keypress events and updates the game state accordingly.

        Args:
            key: The keyboard event containing the key's name, time of press, and modifier information.
        """
        if self.player.health <= 0:
            return  # Prevent actions if the player is defeated

        if self.player_in_battle:
            if self.battle_instance:
                result = self.battle_instance.handle_keypress(key, self.console)
                if result == "victory":
                    self.player_in_battle = False
                    self.room.start_enemy_movement()
                    self.room.enemies.remove(self.battle_instance.enemy)
                    enemy_position = self.room.find_in_room(self.battle_instance.enemy)
                    if enemy_position != (-1, -1):
                        self.room._Room__room[enemy_position] = self.room.default_ground() # type: ignore
                    self.battle_instance = None
                elif result == "escape":
                    self.player_in_battle = False
                    self.room.start_enemy_movement()
                    self.battle_instance.enemy.health = 50
                    self.battle_instance = None
                elif result == "defeat":
                    self.show_death_screen()  # Display death screen
                    exit()  # End the game
            return
        if key.name == "i":
            self.in_inventory = not self.in_inventory
        elif self.in_inventory:
            if key.name == "w":
                self.inventory_gui.navigate_inventory("up")
            elif key.name == "s":
                self.inventory_gui.navigate_inventory("down")
            elif key.name == "enter":
                self.inventory_gui.use_selected_item(self.console)
            elif key.name == "q":
                message = self.inventory_gui.drop_selected_item(self.console)
                self.console.print(message, style="yellow")
        else:
            movement_map = {
                "w": (0, 1),  # Move up
                "s": (0, -1),  # Move down
                "a": (-1, 0),  # Move left
                "d": (1, 0),  # Move right
            }
            if key.name in movement_map:
                result = self.room.move_player(movement_map[key.name])
                if result == "next_room":
                    next_room = self.room.get_next_room(movement_map[key.name])
                    if next_room:
                        self.room = next_room
                        # Add goal for the puzzle room
                        if self.room.name == "Puzzle Room" and "Figure out a way to open the path" not in self.current_goals:
                            self.add_goal("Figure out a way to open the path")
                        # Update goals for the last room
                        elif self.room.name == "Next Room":
                            self.remove_goal("Figure out a way to open the path")
                            self.remove_goal("Find a boat")
                            self.add_goal("Get in the boat")
                elif result == "battle":
                    self.player_in_battle = True
                    self.room.stop_enemy_movement()
                    self.battle_instance = Battle(self.player, self.room.enemies[0])
                    self.room.reset_battle_flag()
                elif result == "win":
                    self.show_win_screen()  # Display the win screen
                    exit()  # End the game
        if self.player_in_battle and key.name == "esc":
            self.player_in_battle = False
            self.room.start_enemy_movement()

    def show_death_screen(self):
        """
        Displays a death screen with a delay before exiting the game.
        """
        self.console.clear()
        death_art = text2art("GAME OVER", font="block")
        self.console.print(death_art, style="bold red", justify="center")
        sleep(3)  # Delay before exiting
        os._exit(0)  # Properly terminate the program

    def show_win_screen(self):
        """
        Displays a win screen with a delay before exiting the game.
        """
        self.console.clear()
        win_art = text2art("YOU WIN!", font="block")
        self.console.print(win_art, style="bold green", justify="center")
        sleep(3)  # Delay before exiting
        os._exit(0)  # Properly terminate the program

    def main_loop(self):
        """
        The main game loop that continuously updates the UI and handles game events.
        """
        with Live(
            console=self.console,
            renderable=self.player_gui(),
            refresh_per_second=20,
            transient=True,
        ) as live:
            sleep(1)
            on_press(self.keypress)
            while True:
                if self.player_in_battle:
                    live.update(self.battle_screen())
                else:
                    if self.room.battle_triggered:
                        self.player_in_battle = True
                        self.room.stop_enemy_movement()
                        self.battle_instance = Battle(self.player, self.room.enemies[0])
                        self.room.reset_battle_flag()
                        continue
                    live.update(self.player_gui())
                sleep(0.2)
