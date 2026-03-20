from dataclasses import dataclass
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from rich.layout import Layout
from rich.console import Group

from inventory.Item import Item
from inventory.Weapon import Weapon, Bat, Gun, FryingPan, Chainsaw, HockeyStick, Fists
from inventory.Heal import Food, Medkit, Bandaid
import settings


current_player = None


class Player:
    """
    The Player class represents a player character in the game, managing their attributes, inventory, and equipped weapon.
    Attributes:
        name (str): The name of the player. Defaults to "John Madden".
        health (int): The player's health level. Defaults to 100.
        stamina (int): The player's stamina level. Defaults to 100.
        focus (int): The player's focus level. Defaults to 100.
        inventory (list[Item]): The player's inventory containing items and weapons.
        equipped_weapon (Weapon | None): The currently equipped weapon. Defaults to Fists.
    Methods:
        __init__(name: str = "John Madden"):
            Initializes the player with default attributes and inventory.
        inv_size() -> int:
            Returns the size of the player's inventory.
        remove_item(item: Item) -> None:
            Removes a specified item from the player's inventory.
        equip_weapon(weapon: Weapon):
            Equips a specified weapon as the currently active weapon.
        get_table() -> Table:
            Returns a rich Table object displaying the player's attributes and equipped weapon.
        get_panel() -> Panel:
            Returns a rich Panel object displaying the player's attributes.
    """
    def __init__(self, name: str = "John Madden"):
        """
        Creates player attributes
        Player name
        Player health
        Player stamina
        Player focus
        """
        self.name = name
        self.health = 100
        self.stamina = 100
        self.focus = 100
        self.inventory: list[Item] = []
        self.equipped_weapon: Weapon | None = None  # Track the currently equipped weapon

        self.inventory.append(Fists())  # Add Fists to the player's inventory
        self.inventory.append(Bat())  # Add Fists to the player's inventory
        self.equipped_weapon = Fists()  # Equip Fists by default

        # Add items to inventory if in testing mode
        if settings.testing:
            self.inventory.extend([Bat(), Gun(), FryingPan(), Chainsaw(), HockeyStick()])  # Add all weapons in testing mode
            self.inventory.append(Food())
            self.inventory.append(Medkit())
            self.inventory.append(Bandaid())


    def inv_size(self) -> int:
        """
        Returns the size of the player's inventory.
        
        Returns
            int: The size of the player's inventory.
        """
        return len(self.inventory)

    def remove_item(self, item: Item) -> None:
        """
        Removes an item from the player's inventory.

        Args:
            item (Item): The item to remove.
        """
        if item in self.inventory:
            self.inventory.remove(item)

    def equip_weapon(self, weapon: Weapon):
        """
        Equip a weapon as the currently active weapon.

        Args:
            weapon (Weapon): The weapon to equip.
        """
        self.equipped_weapon = weapon

    def get_table(self) -> Table:
        """
        Returns player attributes and information in a table.

        Returns:
            Table: Player information and attributes.
        """
        table = Table(expand=True)
        table.add_column(f"{self.name}")
        table.add_row(f"Health: {self.health}", style="red1")
        table.add_row(f"Stamina: {self.stamina}", style="green1")
        table.add_row(f"Focus: {self.focus}", style="orange1")
        if self.equipped_weapon:
            table.add_row(f"Equipped: {self.equipped_weapon.get_name()}", style="cyan")
        else:
            table.add_row("Equipped: None", style="cyan")
        return table
