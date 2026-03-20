class Item:
    """
    Represents an item with a name, description, and drop rarity.
    """

    def __init__(self, name: str, description: str, drop_rarity: float):
        """
        Initializes an Item instance.

        Args:
            name (str): The name of the item.
            description (str): A brief description of the item.
            drop_rarity (float): The rarity of the item as a float.
        """
        self.__name = name
        self.__description = description
        self.__drop_rarity = drop_rarity

    def get_name(self) -> str:
        """
        Retrieves the name of the item.

        Returns:
            str: The name of the item.
        """
        return self.__name

    def get_description(self) -> str:
        """
        Retrieves the description of the item.

        Returns:
            str: The description of the item.
        """
        return self.__description

    def get_drop_rarity(self) -> float:
        """
        Retrieves the drop rarity of the item.

        Returns:
            float: The drop rarity of the item as a float.
        """
        return self.__drop_rarity

    def should_drop(self) -> bool:
        """
        Determines if the item should drop based on its drop chance.

        Returns:
            bool: True if the item should drop, False otherwise.
        """
        from random import random
        return random() <= self.__drop_rarity
