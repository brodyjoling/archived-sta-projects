import subprocess
import sys
import os
import venv
from shutil import rmtree

venv_dir = ".venv"
requirements_path = "requirements.txt"


def create_venv(directory: str) -> int:

    if not os.path.exists(directory):
        print("No existing .venv installation; Creating...")
        venv.create(directory, with_pip=True)
    else:
        print("Existing .venv installation; Continuing...")
    return 0


def python_path() -> str:  # differs based on OS type
    if sys.platform == "win32":
        return os.path.join(venv_dir, "Scripts", "python.exe")
    else:
        return os.path.join(venv_dir, "bin", "python")


def pip_path() -> str:
    if sys.platform == "win32":
        return os.path.join(venv_dir, "Scripts", "pip.exe")
    else:
        return os.path.join(venv_dir, "bin", "pip")


def install_reqs() -> None:
    assert create_venv(venv_dir) == 0
    print("Installing package requirements...")
    try:
        subprocess.check_call([pip_path(), "install", "-r", "requirements.txt"])
    except FileNotFoundError:
        rmtree(venv_dir)
        print("Please install python venv before installation.")
        print(
            "On Debian/Ubuntu systems, you have to install the pythonX.XX-venv package."
        )
        sys.exit()
    print("Packages installed successfully.")
    open("installed", "w").close()


if not os.path.exists("installed"):
    install_reqs()
subprocess.check_call([python_path(), os.path.join("src", "__main__.py")])
