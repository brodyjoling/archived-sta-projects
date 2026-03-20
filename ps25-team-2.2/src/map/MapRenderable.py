class MapRenderable:
    """A renderable icon on the map"""

    def __init__(self, str_rep: str):
        """
        Instansiates the MapRenderable class.

        Args:
            str_rep (str): The icon (as a string) for the renderable.
        """
        self.__str_rep = str_rep

    def set_s(self, new: str) -> None:
        """
        Sets the renderable's icon.

        Args:
            new (str): The new icon.
        """
        self.__str_rep = new

    def render(self) -> str:
        """
        Returns the renderable's icon.

        Returns:
            str: The icon.
        """
        return self.__str_rep
