from __future__ import annotations
from .Heal import Heals
from .Item import Item

class Weapon(Item):
    """
    Represents a weapon in the inventory system.

    Attributes:
        name (str): The name of the weapon.
        description (str): A description of the weapon.
        drop_rarity (float): The rarity of the weapon.
        weapon_damage (str): The damage range of the weapon.
        weapon_durability (int): The durability of the weapon.
    """
    def __init__(self, name: str, description: str, drop_rarity: float, weapon_damage: str, weapon_durability: int):
        """
        Initializes a Weapon instance.

        Args:
            name (str): The name of the weapon.
            description (str): A description of the weapon.
            drop_rarity (float): The rarity of the weapon.
            weapon_damage (str): The damage range of the weapon.
            weapon_durability (int): The durability of the weapon.
        """
        super().__init__(name, description, drop_rarity)
        self.__weapon_damage = weapon_damage
        self.__weapon_durability = weapon_durability

    def get_weapon_damage(self) -> str:
        """
        Gets the weapon's damage range.

        Returns:
            str: The damage range of the weapon.
        """
        return self.__weapon_damage

    def get_weapon_durability(self) -> int:
        """
        Gets the weapon's durability.

        Returns:
            int: The durability of the weapon.
        """
        return self.__weapon_durability

    def reduce_durability(self, amount: int):
        """
        Reduces the weapon's durability by a specified amount.

        Args:
            amount (int): The amount to reduce durability by.
        """
        self.__weapon_durability = max(0, self.__weapon_durability - amount)

    def light_attack(self) -> int:
        """
        Performs a light attack with the weapon.

        Returns:
            int: The minimum damage dealt by the weapon.
        """
        self.reduce_durability(2)
        return int(self.__weapon_damage.split("-")[0])

    def heavy_attack(self) -> int:
        """
        Performs a heavy attack with the weapon.

        Returns:
            int: The maximum damage dealt by the weapon.
        """
        self.reduce_durability(5)
        return int(self.__weapon_damage.split("-")[1])


class Bat(Weapon):
    """
    Represents a Bat weapon.
    """
    def __init__(self):
        """
        Initializes a Bat instance.
        """
        super().__init__("Bat", "A wooden bat. Not much else to it.", 1.00, "15-25", 30)

    def light_attack(self) -> int:
        """
        Performs a light attack with the bat.

        Returns:
            int: The damage dealt by the light attack.
        """
        self.reduce_durability(2)
        self.__last_attack = "light"
        return 15

    def heavy_attack(self) -> int:
        """
        Performs a heavy attack with the bat.

        Returns:
            int: The damage dealt by the heavy attack.
        """
        self.reduce_durability(10)
        self.__last_attack = "heavy"
        return 25


class Gun(Weapon):
    """
    Represents a Gun weapon.
    """
    def __init__(self):
        """
        Initializes a Gun instance.
        """
        super().__init__("Gun", "A firearm with limited ammo.", 0.50, "50", 30)
        self.__ammo = 12

    def shoot(self) -> str:
        """
        Shoots the gun, consuming ammo.

        Returns:
            str: A message indicating the result of the shot.
        """
        if self.__ammo > 0:
            self.__ammo -= 1
            return "Bang! You dealt 50 damage."
        return "You are out of ammo. You must find more ammo."

    def get_ammo(self) -> int:
        """
        Gets the remaining ammo.

        Returns:
            int: The amount of ammo left.
        """
        return self.__ammo

    def attack_message(self) -> str:
        """
        Gets the attack message for the gun.

        Returns:
            str: The attack message.
        """
        return "You fire the gun, dealing 50 damage."


class Inventory(Weapon, Heals):    
    def add_to_inventory(self, player: Player): # type: ignore
        """
        Adds an item to the player's inventory 
        for later use in the game
        """
        if isinstance(self, Weapon) or isinstance(self, Heals):
            player.player_inventory.append(self) # type: ignore
            print(f"{self.name} has been added to {player.name}'s inventory") # type: ignore
        else:
            print("Invalid item. Only weapons or heals can be added to your inventory")
        
    def view_inventory(self, player: Player): # type: ignore
        """
        Function that allows the player
        to view all items currently 
        stored in players inventory
        """
        if not player.player_inventory: # type: ignore
            print("Your inventory is empty")
            return
        
        print(f"{player.name}'s Inventory:")
        for item in player.player_inventory: # type: ignore
            if isinstance(item, Weapon):
                print(f"Weapon: {item.name}, Damage: {item.weapon_damage}, Durability: {item.weapon_durability}") # type: ignore
            elif isinstance(item, Heals):
                print(f"Heal: {item.name}, Healing Amount: {item.heal_amount}") # type: ignore
            else:
                print(f"{item.name} is an unknown name")
class FryingPan(Weapon):
    """
    Represents a Frying Pan weapon.
    """
    def __init__(self):
        """
        Initializes a Frying Pan instance.
        """
        super().__init__("Frying Pan", "A kitchen essential turned zombie deterrent. Non-stick, of course.", 0.75, "10-20", 25)

    def light_attack(self) -> int:
        """
        Performs a light attack with the frying pan.

        Returns:
            int: The damage dealt by the light attack.
        """
        self.reduce_durability(1)
        return 10

    def heavy_attack(self) -> int:
        """
        Performs a heavy attack with the frying pan.

        Returns:
            int: The damage dealt by the heavy attack.
        """
        self.reduce_durability(5)
        return 20

    def attack_message(self) -> str:
        """
        Gets the attack message for the frying pan.

        Returns:
            str: The attack message.
        """
        return "You swing the frying pan, dealing damage."


class Chainsaw(Weapon):
    """
    Represents a Chainsaw weapon.
    """
    def __init__(self):
        """
        Initializes a Chainsaw instance.
        """
        super().__init__("Chainsaw", "For when you need to cut through... anything. Loud but effective.", 0.30, "40-60", 15)

    def light_attack(self) -> int:
        """
        Performs a light attack with the chainsaw.

        Returns:
            int: The damage dealt by the light attack.
        """
        self.reduce_durability(3)
        return 40

    def heavy_attack(self) -> int:
        """
        Performs a heavy attack with the chainsaw.

        Returns:
            int: The damage dealt by the heavy attack.
        """
        self.reduce_durability(7)
        return 60

    def attack_message(self) -> str:
        """
        Gets the attack message for the chainsaw.

        Returns:
            str: The attack message.
        """
        return "You rev the chainsaw, dealing massive damage."


class HockeyStick(Weapon):
    """
    Represents a Hockey Stick weapon.
    """
    def __init__(self):
        """
        Initializes a Hockey Stick instance.
        """
        super().__init__("Hockey Stick", "For slapshots and slapping zombies. A true multi-tool.", 0.85, "8-15", 20)

    def light_attack(self) -> int:
        """
        Performs a light attack with the hockey stick.

        Returns:
            int: The damage dealt by the light attack.
        """
        self.reduce_durability(1)
        return 8

    def heavy_attack(self) -> int:
        """
        Performs a heavy attack with the hockey stick.

        Returns:
            int: The damage dealt by the heavy attack.
        """
        self.reduce_durability(4)
        return 15

    def attack_message(self) -> str:
        """
        Gets the attack message for the hockey stick.

        Returns:
            str: The attack message.
        """
        return "You swing the hockey stick, dealing damage."


class Fists(Weapon):
    """
    Represents Fists as a weapon.
    """
    def __init__(self):
        """
        Initializes a Fists instance.
        """
        super().__init__("Fists", "Your trusty fists. Always ready for action.", 1.00, "5-10", 9999)

    def light_attack(self) -> int:
        """
        Performs a light attack with fists.

        Returns:
            int: The damage dealt by the light attack.
        """
        return 5

    def heavy_attack(self) -> int:
        """
        Performs a heavy attack with fists.

        Returns:
            int: The damage dealt by the heavy attack.
        """
        return 10

    def attack_message(self) -> str:
        """
        Gets the attack message for fists.

        Returns:
            str: The attack message.
        """
        return "You throw a punch, dealing damage with your fists."
