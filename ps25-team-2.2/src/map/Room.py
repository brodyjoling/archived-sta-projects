from __future__ import annotations
import time
from random import choice, randint
from typing import Type
import threading
from characters.Enemy import Enemy
from characters.enemies.Zombie import Zombie
from map import map_settings
from map.MapRenderable import MapRenderable
from map.Obstacles import Obstacle, Rock, Tree, Grass, Water, Wave, Boat, FLAGS

def choose_random_direction() -> tuple[int, int]:
    """
    Chooses a random direction represented by a tuple of integers.

    Returns:
        tuple[int, int]: A random direction (e.g., (0, 1) -> up).
    """
    from random import randint

    match randint(0, 4):
        case 1:
            return 0, 1
        case 2:
            return 0, -1
        case 3:
            return 1, 0
        case 4:
            return -1, 0
    return -1, -1


class Room:
    """
    Represents a room in the game.
    """

    ROOM_PRESETS = {
        "land": {"emoji": ":evergreen_tree:", "background": "dark_green"},
        "ocean": {"emoji": ":water_wave:", "background": "blue"},
        "desert": {"emoji": ":cactus:", "background": "yellow"},
        "mountain": {"emoji": ":mountain:", "background": "gray"},
    }

    def __init__(
        self,
        name: str,
        description: str,
        room_type: str = "land",
        size: tuple[int, int] = map_settings.room_size,
        enemy_count: int = map_settings.default_enemy_count,
        enemy_types: list[Type[Enemy]] = [Zombie],
        has_puzzle: bool = False,  # New attribute for puzzle rooms
        connections: dict[str, Room] = None,  # Add connections for room transitions # type: ignore
    ):
        """
        Initializes the Room class.

        Args:
            name (str): The name of the room.
            description (str): The description of the room.
            room_type (str): The type of the room.
            size (tuple[int, int]): The size of the room (x, y).
            enemy_count (int): The number of enemies to spawn.
            enemy_types (list[Type[Enemy]]): A list of Enemy classes.
            has_puzzle (bool): Indicates if the room has a puzzle.
            connections (dict[str, Room]): Connections to other rooms.
        """
        self.name = name
        self.description = description
        self.room_type = room_type
        self.preset = self.ROOM_PRESETS.get(room_type, {"emoji": ":question:", "background": "black"})
        self.has_puzzle = has_puzzle  # Initialize puzzle attribute
        self.connections = connections or {}

        if self.room_type == "ocean":
            self.default_ground = Water
            self.boatNotFound = True
        else:
            self.default_ground = Grass
        self.player_location: tuple[int, int] = (0, 0)
        self.__size = size
        self.enemy_count = enemy_count
        self.enemies: list[Enemy] = []
        self.enemy_types = enemy_types
        self.stop_event = threading.Event()
        self.enemy_thread = threading.Thread(
            target=self.move_enemies, args=(self.stop_event,), daemon=True
        )
        self.__room = self.__generate_room()
        self.start_enemy_movement()
        self.battle_triggered = False

    def __generate_room(self) -> dict[tuple[int, int], MapRenderable]:
        """
        Generates the room layout.

        Returns:
            dict[tuple[int, int], MapRenderable]: A dictionary mapping coordinates to MapRenderables.
        """
        room: dict[tuple[int, int], MapRenderable] = {}
        for x in range(self.__size[0]):
            for y in range(self.__size[1]):
                room[(x, y)] = self.default_ground()

        # Add obstacles and features for the puzzle room
        if self.name == "Puzzle Room":
            self.puzzle_solved = False
            self.hole_location = (self.__size[0] // 2, self.__size[1] // 2)
            self.boulder_location = (self.hole_location[0] - 1, self.hole_location[1])
            room[self.hole_location] = MapRenderable(":hole:")
            room[self.boulder_location] = MapRenderable(":gear:")
            for x in range(self.__size[0] - 3, self.__size[0]):
                room[(x, self.__size[1] // 2)] = Rock()

        # Add features for the new room beyond the puzzle
        if self.name == "Next Room":
            self.boat_location = (self.__size[0] // 2, self.__size[1] // 2)
            room[self.boat_location] = MapRenderable(":speedboat:")

        for i in range(5):
            if self.room_type == "ocean":
                room[
                    (randint(0, self.__size[0] - 1), randint(0, self.__size[1] - 1))
                ] = choice([Wave, Boat])()
            else:
                room[
                    (randint(0, self.__size[0] - 1), randint(0, self.__size[1] - 1))
                ] = choice([Rock, Tree])()
        for i in range(self.enemy_count):
            enemy = Zombie(self.room_type)
            location = (randint(0, self.__size[0] - 1), randint(0, self.__size[1] - 1))
            room[location] = enemy
            self.enemies.append(enemy)
        return room

    def move_player(self, direction: tuple[int, int]) -> tuple[int, int] | str:
        """
        Moves the player in a given direction.

        Args:
            direction (tuple[int, int]): The direction to move the player.
        Returns:
            tuple[int, int] | str: The new position of the player or "next_room" if transitioning to another room.
        """
        new_position: tuple[int, int] = (
            self.player_location[0] + direction[0],
            self.player_location[1] + direction[1],
        )

        # Handle puzzle logic for the Puzzle Room
        if self.name == "Puzzle Room" and new_position == self.boulder_location:
            boulder_new_position = (
                self.boulder_location[0] + direction[0],
                self.boulder_location[1] + direction[1],
            )
            if boulder_new_position == self.hole_location:
                self.__room[self.hole_location] = MapRenderable(":white_heavy_check_mark:")
                self.__room[self.boulder_location] = self.default_ground()
                self.boulder_location = None
                self.puzzle_solved = True
                self.description = "The path to the east is now open."
                self.connections["east"] = Room(
                    name="Next Room",
                    description="A new room beyond the puzzle.",
                    room_type="land",
                )
            elif boulder_new_position in self.__room and isinstance(
                self.__room[boulder_new_position], self.default_ground
            ):
                self.__room[boulder_new_position] = MapRenderable(":gear:")
                self.__room[self.boulder_location] = self.default_ground()
                self.boulder_location = boulder_new_position
            return self.player_location

        # Prevent room transitions if enemies are still present
        if new_position not in self.__room.keys() and self.enemies:
            return self.player_location

        # Handle boat interaction in the "Next Room"
        if self.name == "Next Room" and new_position == self.boat_location:
            return "win"

        if new_position not in self.__room.keys():
            # Check if moving to the next room
            if direction == (0, 1) and "north" in self.connections:
                return "next_room"
            elif direction == (0, -1) and "south" in self.connections:
                return "next_room"
            elif direction == (-1, 0) and "west" in self.connections:
                return "next_room"
            elif direction == (1, 0) and "east" in self.connections:
                return "next_room"
            return self.player_location
        new_tile = self.__room[new_position]

        if isinstance(new_tile, Obstacle) and FLAGS.COLLIDEABLE in new_tile.get_flags():
            if FLAGS.IMMOVABLE in new_tile.get_flags():
                return self.player_location
            further_position = (
                new_position[0] + direction[0],
                new_position[1] + direction[1],
            )
            if further_position not in self.__room.keys():
                return self.player_location
            if isinstance(self.__room[further_position], self.default_ground):
                self.__room[further_position] = new_tile
                self.__room[new_position] = self.default_ground()

        if isinstance(new_tile, Enemy):
            self.battle_triggered = True
            return "battle"

        self.__room[self.player_location] = self.default_ground()  # Clear old position
        self.player_location = new_position
        self.__room[self.player_location] = MapRenderable(":person_walking:")  # Update new position
        return new_position

    def get_next_room(self, direction: tuple[int, int]) -> Room:
        """
        Returns the next room based on the direction.

        Args:
            direction (tuple[int, int]): The direction to move to the next room.
        Returns:
            Room: The next room instance.
        """
        if direction == (0, 1):
            return self.connections.get("north") # type: ignore
        elif direction == (0, -1):
            return self.connections.get("south") # type: ignore
        elif direction == (-1, 0):
            return self.connections.get("west") # type: ignore
        elif direction == (1, 0):
            return self.connections.get("east") # type: ignore
        return self

    def get_available_paths(self) -> str:
        """
        Returns a string describing available paths based on room connections.

        Returns:
            str: Subtle messages about available paths.
        """
        return " ".join(f"You see a path to the {direction}." for direction in self.connections.keys())

    def reset_battle_flag(self):
        """
        Resets the battle flag after the battle is handled.
        """
        self.battle_triggered = False

    def start_enemy_movement(self):
        """
        Starts the enemy movement thread.
        """
        self.stop_event.clear()
        if not self.enemy_thread.is_alive():
            self.enemy_thread = threading.Thread(
                target=self.move_enemies, args=(self.stop_event,), daemon=True
            )
            self.enemy_thread.start()

    def stop_enemy_movement(self):
        """
        Stops the enemy movement thread.
        """
        self.stop_event.set()

    def move_enemies(self, stop_event: threading.Event) -> None:
        """
        Moves enemies in random directions.

        Args:
            stop_event (threading.Event): The event for stopping the thread.
        """
        while True:
            if stop_event.is_set():
                time.sleep(0.1)
                continue
            for enemy in self.enemies:
                self.move_enemy(enemy, choose_random_direction())
            time.sleep(1)

    def find_in_room(self, item: object) -> tuple[int, int]:
        """
        Finds the given object in the room.

        Args:
            item (object): The object to find.
        Returns:
            tuple[int, int]: The coordinates of the object or (-1, -1) if not found.
        """
        for key, value in self.__room.items():
            if id(item) == id(value):
                return key
        return -1, -1

    def move_enemy(self, enemy: Enemy, direction: tuple[int, int]) -> tuple[int, int]:
        """
        Moves an enemy in the given direction.

        Args:
            enemy (Enemy): The enemy to move.
            direction (tuple[int, int]): The direction to move the enemy.
        Returns:
            tuple[int, int]: The new location of the enemy.
        """
        current_position = self.find_in_room(enemy)
        new_position = (
            current_position[0] + direction[0],
            current_position[1] + direction[1],
        )
        if new_position not in self.__room.keys() or not isinstance(
            self.__room[new_position], self.default_ground
        ):
            return current_position
        temp = enemy
        self.__room[current_position] = self.default_ground()
        self.__room[new_position] = temp # type: ignore
        return new_position

    def render(self) -> str:
        """
        Constructs a visual string for the terminal.

        Returns:
            str: The room as a string.
        """
        visual_str = f"[{self.preset['background']}]{self.name}[/]\n"
        visual_str += f"[{self.preset['background']}]{self.description}[/]\n\n"
        for y in range(self.__size[1] - 1, -1, -1):
            for x in range(self.__size[0]):
                key = (x, y)
                if self.player_location == key:
                    visual_str += f"[white on {self.preset['background']}]:person_walking:[/white on {self.preset['background']}]"
                    continue
                visual_str += self.__room[key].render()
            visual_str += "\n"
        return visual_str


# Example instantiation of the new rooms
puzzle_room = Room(
    name="Puzzle Room",
    description="A room with a hole and a boulder. Move the boulder into the hole to open the path to the east.",
    room_type="land",
    has_puzzle=True,
    enemy_count=0,  # No enemies in the puzzle room
)

enemy_heavy_room = Room(
    name="Enemy Heavy Room",
    description="A dangerous room filled with more enemies than usual.",
    room_type="land",
    enemy_count=map_settings.default_enemy_count + 3,  # Increase enemy count
)

Room("Test", "test").render()
