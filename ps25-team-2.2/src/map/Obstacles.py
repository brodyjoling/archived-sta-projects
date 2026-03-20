from enum import Enum

from map.MapRenderable import MapRenderable


class FLAGS(Enum):
    """
    Flag enumerables for the Obstacle class.
    """

    # Flags
    IMMOVABLE = "immovable"
    COLLIDEABLE = "collideable"

    def __eq__(self, other):
        if isinstance(other, type(self)):
            return self.value == other.value
        return False


class Obstacle(MapRenderable):
    """
    the Obstacle class.
    """

    def __init__(self, id: str, str_rep: str, *flags: FLAGS):
        """
        Instansiates the Obstacle class.

        Args:
            id (str): The id of the object, usually the class name in lowercase.
            str_rep (str): The icon to be displayed as a MapRenderable
            *flags (FLAGS): The Obstacle flags for behaviour.
        """
        super().__init__(str_rep)
        self.id = id
        self.__flags = flags

    def get_flags(self) -> tuple[FLAGS, ...]:
        """
        Returns the Obstacle's FLAGS.

        Returns:
            tuple(FLAGS): The FLAGS
        """
        return self.__flags

    def __eq__(self, other):
        return self.id == other.id


class Rock(Obstacle):
    """
    The Rock class.
    """

    def __init__(self):
        """
        Instansiates the Rock class.
        """
        super().__init__(
            "rock",
            "[white on dark_green]:sun_behind_large_cloud: [/white on dark_green]",
            FLAGS.COLLIDEABLE,
            FLAGS.IMMOVABLE,
        )


class Tree(Obstacle):
    """
    The Tree class.
    """

    def __init__(self):
        """
        Instansiates the Tree class.
        """
        super().__init__(
            "tree",
            "[white on dark_green]:evergreen_tree:[/white on dark_green]",
            FLAGS.COLLIDEABLE,
            FLAGS.IMMOVABLE,
        )


class Wave(Obstacle):
    """
    The Wave class.
    """

    def __init__(self):
        """
        Instansiates the Wave class.
        """
        super().__init__(
            "wave",
            "[white on blue]:water_wave:[/white on blue]",
            FLAGS.IMMOVABLE,
        )


class Boat(Obstacle):
    def __init__(self):
        super().__init__(
            "boat",
            "[white on blue]:speedboat:[/white on blue]",
            FLAGS.COLLIDEABLE,
        )


class Grass(Obstacle):
    def __init__(self):
        super().__init__(
            "grass", "[conceal on dark_green]\u20a2 [/conceal on dark_green]"
        )


class Water(Obstacle):
    def __init__(self):
        super().__init__("water", "[conceal on blue]\u20a2 [/conceal on blue]")
