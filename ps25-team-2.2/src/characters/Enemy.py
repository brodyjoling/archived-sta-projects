from rich.table import Table

from inventory.Heal import Bandaid, Food, Medkit
from inventory.Weapon import Bat, Gun, FryingPan, Chainsaw, HockeyStick


class Enemy:
    def __init__(self, name: str, damage: int, health: int):
        """
        Creates Enemy attributes
        Enemey name
        Enemy damage
        Enemey health
        """
        self.name: str = name
        self.damage: int = damage
        self.health: int = health
        self.loot_table = [
            Bandaid(), Food(), Medkit(), Bat(), Gun(), FryingPan(), Chainsaw(), HockeyStick()  # Weapons
        ]

    def get_table(self) -> Table:
        table = Table()
        table.add_column(self.name, no_wrap=True)
        table.add_row(str(self.health), style="red1")
        return table
