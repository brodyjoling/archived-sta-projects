from __future__ import annotations
from inventory.Item import Item

class Heals(Item):
    """
    Represents a healing item that can restore a player's health.
    """

    def __init__(self, name: str, description: str, drop_rarity: float, healing: int):
        """
        Initialize a Heals object.

        :param name: Name of the healing item.
        :param description: Description of the healing item.
        :param drop_rarity: Drop rarity of the healing item.
        :param healing: Amount of health restored by the item.
        """
        super().__init__(name, description, drop_rarity)
        self.__healing = healing

    def heal(self, player: Player) -> str:  # type: ignore
        """
        Heal the player and return a message.

        :param player: The player to be healed.
        :return: A message indicating the player's health status.
        """
        if player.health == 100:
            return "You are already at full health and cannot use this item."
        player.health = min(player.health + self.__healing, 100)
        player.remove_item(self)
        return f"Your health is now {player.health}"

    def get_healing(self) -> int:
        """
        Get the amount of health restored by the item.

        :return: The healing amount.
        """
        return self.__healing


class Food(Heals):
    """
    Represents a Food item that restores 30 health.
    """

    def __init__(self):
        """
        Initialize a Food object.
        """
        super().__init__("Food", "Restores 30 health.", 0.80, 30)


class Medkit(Heals):
    """
    Represents a Medkit item that fully restores health.
    """

    def __init__(self):
        """
        Initialize a Medkit object.
        """
        super().__init__("Medkit", "Fully restores health.", 0.50, 100)


class Bandaid(Heals):
    """
    Represents a Bandaid item that restores 15 health.
    """

    def __init__(self):
        """
        Initialize a Bandaid object.
        """
        super().__init__("Bandaid", "Restores 15 health.", 0.90, 15)
