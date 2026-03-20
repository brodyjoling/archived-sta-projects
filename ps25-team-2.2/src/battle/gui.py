from rich import box
from rich.layout import Layout
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich.console import Group
from characters.Enemy import Enemy
from characters.Player import Player
from inventory.InventoryGUI import InventoryGUI
from inventory.Weapon import Weapon, Fists, Bat, Gun, FryingPan, Chainsaw, HockeyStick
from inventory.Heal import Bandaid, Heals  # Import low-tier healing item
from random import randint, choice, choices
from time import sleep
from art import text2art # type: ignore
import os  # Add import for os


class Battle:
    """
    Represents a battle between a player and an enemy.

    Attributes:
        player (Player): The player instance.
        enemy (Enemy): The enemy instance.
        selected_button (int): Index of the currently selected button.
        inventory_index (int): Index of the selected inventory item.
        in_inventory (bool): Flag to toggle inventory view.
        inventory_gui (InventoryGUI): Inventory GUI instance.
        battle_log (list): Log of battle messages.
    """

    def __init__(self, player_instance: Player, enemy_instance: Enemy):
        self.player = player_instance
        self.enemy = enemy_instance
        self.selected_button = 0
        self.inventory_index = 0
        self.in_inventory = False
        self.inventory_gui = InventoryGUI(self.player)
        self.battle_log = []

    def gui(self) -> Layout:
        """
        Constructs the battle GUI.

        Returns:
            Layout: The layout of the battle GUI.
        """
        player_info: Table = self.player.get_table()
        enemy_info: Table = self.enemy.get_table()
        gui: Layout = Layout()
        gui.split_column(Layout(name="upper", ratio=3), Layout(name="lower", ratio=1))
        gui["upper"].split_row(
            Layout(name="left", ratio=1),
            Layout(name="center", ratio=2),
            Layout(name="right", ratio=1),
        )
        gui["upper"]["left"].update(player_info)
        gui["upper"]["right"].update(enemy_info)

        log_panel = Panel(
            Group(*self.battle_log[-5:]),
            title="Battle Log",
            border_style="cyan",
        )
        gui["upper"]["center"].update(log_panel)

        buttons = ["ATTACK", "SKILLS", "INVENTORY", "ESCAPE"]
        button_panels = [
            Panel(
                Text(button, justify="center"),
                box=box.HEAVY_EDGE,
                border_style="yellow" if i == self.selected_button else "white",
            )
            for i, button in enumerate(buttons)
        ]

        if self.in_inventory:
            gui["lower"].update(self.inventory_gui.render_inventory())
        else:
            gui["lower"].split_row(
                *[Layout(name=f"btn{i}") for i in range(len(buttons))]
            )
            for i, panel in enumerate(button_panels):
                gui["lower"][f"btn{i}"].update(panel)

        return gui

    def drop_loot(self) -> list:
        """
        Determines the loot dropped after a battle.

        Returns:
            list: A list of dropped items.
        """
        loot_pool = self.enemy.loot_table  # Assume enemy has a loot table
        dropped_items = choices(loot_pool, k=randint(1, len(loot_pool)))

        # Ensure at least one low-tier healing item is included
        if not any(isinstance(item, Heals) for item in dropped_items):  # type: ignore
            dropped_items.append(Bandaid())

        return dropped_items

    def attack(self, console) -> str | None:
        """
        Handles the player's attack on the enemy.

        Args:
            console (Console): The console instance.

        Returns:
            str | None: "victory" if the enemy is defeated, otherwise None.
        """
        if not self.player.equipped_weapon:
            self.battle_log.append("You have no weapon equipped!")
            return

        weapon = self.player.equipped_weapon
        damage = weapon.light_attack()
        self.enemy.health -= damage

        if isinstance(weapon, Fists):
            self.battle_log.append(f"You throw a punch with your {weapon.get_name()}, dealing {damage} damage!")
        elif isinstance(weapon, Bat):
            self.battle_log.append(f"You swung the {weapon.get_name()} and knocked {damage} sense out of the enemy!")
        elif isinstance(weapon, Gun):
            self.battle_log.append(f"You fired the {weapon.get_name()} and dealt {damage} damage. Bang!")
        elif isinstance(weapon, FryingPan):
            self.battle_log.append(f"You smacked the enemy with the {weapon.get_name()}! Breakfast is served with {damage} damage!")
        elif isinstance(weapon, Chainsaw):
            self.battle_log.append(f"You revved up the {weapon.get_name()} and shredded the enemy for {damage} damage!")
        elif isinstance(weapon, HockeyStick):
            self.battle_log.append(f"You took a slapshot with the {weapon.get_name()} and scored {damage} damage!")

        if self.enemy.health <= 0:
            self.battle_log.append(f"You defeated the {self.enemy.name}!")
            loot = self.drop_loot()
            if loot:
                self.battle_log.append("You found the following loot:")
                for item in loot:
                    self.battle_log.append(f"- {item.get_name()}")
                    self.player.inventory.append(item)  # Add to player's inventory
            return "victory"

        if self.enemy.health > 0:
            result = self.enemy_attack(console)
            if result == "defeat":
                # loss
                defeat_art = text2art("Defeat", font="block")
                console.print(defeat_art, style="bold red")
                sleep(2)
                exit()

    def enemy_attack(self, console) -> str | None:
        """
        Handles the enemy's attack on the player.

        Args:
            console (Console): The console instance.

        Returns:
            str | None: "defeat" if the player is defeated, otherwise None.
        """
        attack_type = choice(["light", "heavy"])
        if attack_type == "light":
            damage = randint(5, 10)
            self.battle_log.append(Text(f"The {self.enemy.name} used a light attack and dealt {damage} damage!", style="red"))
        else:
            damage = randint(10, 20)
            self.battle_log.append(Text(f"The {self.enemy.name} used a heavy attack and dealt {damage} damage!", style="bold red"))

        self.player.health -= damage
        if self.player.health <= 0:
            self.battle_log.append(Text("You were defeated!", style="bold red"))
            sleep(2)
            self.show_death_screen(console)  # Transition to death screen
            return "defeat"

    def show_death_screen(self, console):
        """
        Displays the death screen and exits the game.

        Args:
            console (Console): The console instance.
        """
        console.clear()
        defeat_art = text2art("DEFEAT", font="block")
        console.print(defeat_art, style="bold red", justify="center")
        sleep(3)
        os._exit(0)  # Properly terminate the program

    def handle_keypress(self, key, console) -> str | None:
        """
        Handles keypress events during the battle.

        Args:
            key: The key pressed by the user.
            console (Console): The console instance.

        Returns:
            str | None: "victory", "escape", or "defeat" based on the outcome, otherwise None.
        """
        if self.in_inventory:
            if key.name == "w":
                self.inventory_gui.navigate_inventory("up")
            elif key.name == "s":
                self.inventory_gui.navigate_inventory("down")
            elif key.name == "enter":
                message = self.inventory_gui.use_selected_item(console)
                self.battle_log.append(Text(message, style="green"))
            elif key.name == "q":
                message = self.inventory_gui.drop_selected_item(console)
                self.battle_log.append(Text(message, style="yellow"))
            elif key.name == "esc":
                self.in_inventory = False
        else:
            if key.name == "a":
                self.selected_button = (self.selected_button - 1) % 4
            elif key.name == "d":
                self.selected_button = (self.selected_button + 1) % 4
            elif key.name == "enter":
                if self.selected_button == 0:
                    result = self.attack(console)
                    if result == "victory":
                        self.battle_log.append(Text("You won the battle!", style="bold green"))
                        sleep(2)
                        return "victory"
                    elif result == "defeat":
                        return "defeat"
                elif self.selected_button == 1:
                    self.battle_log.append(Text("Skills are not implemented yet!", style="yellow"))
                elif self.selected_button == 2:
                    self.in_inventory = True
                elif self.selected_button == 3:
                    escape_chance = randint(1, 100)
                    if escape_chance <= 50:
                        self.battle_log.append(Text("You successfully escaped!", style="bold green"))
                        self.enemy.health = 50
                        sleep(2)
                        return "escape"
                    else:
                        self.battle_log.append(Text("Escape failed!", style="bold red"))
                        self.enemy_attack(console)
