import map.map_settings as map_settings
from map.Room import Room


class Map:
    """
    A class representing the in-game Map.
    """

    def __init__(
        self,
        name: str,
        description: str | None,
        size: tuple[int, int] = map_settings.map_size,
    ):
        """
        The constructor for the Map class.

        Args:
            name (str): Name of the map.
            description (str): The description of the map.
            size (tuple[int, int]): The size of the map (defaults to map_settings.map_size)
        """
        self.name: str = name
        self.description: str | None = description
        self.__size: tuple[int, int] = size
        self.rooms: list[Room] = []
        self.current_room: Room | None = None

    def get_size(self) -> tuple[int, int]:
        """
        Returns the size of the map.

        Returns:
            tuple[int, int]: The map size.
        """
        return self.__size

    def move_to_room(self, direction: str) -> Room | None:
        """
        Moves to the next room based on the direction.

        Args:
            direction (str): The direction to move (e.g., "north", "south").

        Returns:
            Room | None: The next room if it exists, otherwise None.
        """
        if self.current_room and direction in ["north", "south"] and direction in self.current_room.connections:
            self.current_room = self.current_room.connections[direction]
            return self.current_room
        return None

    def create_demo_map(self):
        """
        Creates a demo map with three rooms connected west to east.
        """
        # Create rooms
        starting_room = Room(
            name="Starting Room",
            description="This is the starting room.",
            room_type="land",
        )
        puzzle_room = Room(
            name="Puzzle Room",
            description="A mysterious room with an unimplemented puzzle.",
            room_type="land",
            has_puzzle=True,
            enemy_count=0,
        )
        enemy_heavy_room = Room(
            name="Enemy Heavy Room",
            description="A dangerous room filled with more enemies than usual.",
            room_type="land",
            enemy_count=map_settings.default_enemy_count + 3,
        )

        # Connect rooms
        starting_room.connections["east"] = puzzle_room
        puzzle_room.connections["west"] = starting_room
        puzzle_room.connections["east"] = enemy_heavy_room
        enemy_heavy_room.connections["west"] = puzzle_room

        # Add rooms to the map
        self.rooms = [starting_room, puzzle_room, enemy_heavy_room]
        self.current_room = starting_room
