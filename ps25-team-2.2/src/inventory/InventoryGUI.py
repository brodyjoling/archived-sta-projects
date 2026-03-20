from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from rich.layout import Layout
from rich.console import Group
from inventory.Item import Item
from inventory.Heal import Heals
from inventory.Weapon import Weapon


class InventoryGUI:
    """
    A GUI class for managing and displaying the player's inventory.
    Provides functionality for navigating, using, and equipping items.
    """

    def __init__(self, player):
        """
        Initializes the InventoryGUI with the player object.

        Args:
            player: The player object whose inventory is managed.
        """
        self.player = player
        self.inventory_index = 0
        self.scroll_offset = 0

    def render_inventory(self) -> Layout:
        """
        Creates a 2x1 layout for inventory management.

        Returns:
            Layout: A layout object with item selection on the left
                    and item details on the right.
        """
        layout = Layout()
        layout.split_row(
            Layout(name="left", ratio=1),
            Layout(name="right", ratio=2)
        )

        visible_items = self.player.inventory[self.scroll_offset:self.scroll_offset + 5]
        item_texts = [
            Text(f"> {item.get_name()}" if index + self.scroll_offset == self.inventory_index else f"  {item.get_name()}", style="yellow1")
            for index, item in enumerate(visible_items)
        ]
        layout["left"].update(Panel(Group(*item_texts), title="Inventory", border_style="blue"))

        if self.player.inventory:
            selected_item = self.player.inventory[self.inventory_index]
            item_details = Text(f"Name: {selected_item.get_name()}\nDescription: {selected_item.get_description()}", style="green")
            layout["right"].update(Panel(item_details, title="Item Details", border_style="green"))
        else:
            layout["right"].update(Panel(Text("No items in inventory.", style="red"), title="Item Details", border_style="red"))

        return layout

    def navigate_inventory(self, direction: str):
        """
        Navigates through the inventory.

        Args:
            direction (str): "up" or "down" to change the selected item.
        """
        if self.player.inventory:
            if direction == "up":
                self.inventory_index = (self.inventory_index - 1) % len(self.player.inventory)
                if self.inventory_index < self.scroll_offset:
                    self.scroll_offset = max(0, self.scroll_offset - 1)
            elif direction == "down":
                self.inventory_index = (self.inventory_index + 1) % len(self.player.inventory)
                if self.inventory_index >= self.scroll_offset + 5:
                    self.scroll_offset = min(len(self.player.inventory) - 5, self.scroll_offset + 1)

    def use_selected_item(self, console) -> str:
        """
        Uses the currently selected item or equips it if it's a weapon.

        Args:
            console: The console to print messages to.

        Returns:
            str: A message indicating the result of using or equipping the item.
        """
        if self.player.inventory:
            selected_item = self.player.inventory[self.inventory_index]
            if isinstance(selected_item, Heals):
                message = selected_item.heal(self.player)
                self.player.remove_item(selected_item)
                self.inventory_index = min(self.inventory_index, len(self.player.inventory) - 1)
                return message
            elif isinstance(selected_item, Weapon):
                self.player.equip_weapon(selected_item)
                return f"You equipped {selected_item.get_name()}."
        return "No item selected or item cannot be used."

    def drop_selected_item(self, console) -> str:
        """
        Drops the currently selected item from the inventory.

        Args:
            console: The console to print messages to.

        Returns:
            str: A message indicating the result of dropping the item.
        """
        if self.player.inventory:
            selected_item = self.player.inventory[self.inventory_index]
            self.player.remove_item(selected_item)
            self.inventory_index = min(self.inventory_index, len(self.player.inventory) - 1)
            return f"You dropped {selected_item.get_name()}."
        return "No item selected to drop."
