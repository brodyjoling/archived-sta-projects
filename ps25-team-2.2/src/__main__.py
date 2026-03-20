import sys
import Menu
import settings


def main():
    """
    The entrypoint of the game. Technically.
    """
    if len(sys.argv) > 1:
        if "-t" in sys.argv:
            settings.testing = True
    menu = Menu.Menu()
    menu.menu_loop()


if __name__ == "__main__":
    main()
