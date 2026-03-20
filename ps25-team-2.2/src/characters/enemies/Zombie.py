from characters.Enemy import Enemy
from map.MapRenderable import MapRenderable


class Zombie(MapRenderable, Enemy):
    """
    Represents an enemy character, the Zombie.

    Attributes:
        room_type (str): The type of room. Used for style formatting.
    """
    def __init__(self, room_type: str = "land"):
        if room_type == "ocean":
            MapRenderable.__init__(self, "[white on blue]:zombie:[/white on blue]")
        else:
            MapRenderable.__init__(self, "[white on dark_green]:zombie:[/white on dark_green]")
        Enemy.__init__(self, "Zombie", 10, 50)  # Provide required parameters


class BaseZombie(Enemy):
    """
    Instance of Zombie. 
    Has 50 health
    Deals 10 damage.
    Attributes:
        name (str): The name.
        health (int): The character's health.
        damage(int): The damage to do per attack.
    """
    def __init__(self):
        """
        Instance of Zombie.
        BaseZombie has 50 health.
        BaseZombie deals 10 damage.
        """
        self.name = "Zombie"
        self.health = 50
        self.damage = 10

    def enemy_defeated(self):
        """
        Enemy defeat check
        
        Returns:
            str | None: if enemy has been defeated.
        """
        if self.health < 0:
            return f"You have killed the {self.name}"
