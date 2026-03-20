from .gui import Battle
from ..characters.Player import Player
from ..characters.enemies.Zombie import Zombie
from rich.console import Console

cons = Console()
cons.print(Battle(Player(), Zombie()).gui())
