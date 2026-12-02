"""Session 14: folders inside folders, counted by a function that calls itself."""


class Folder:
    """A folder that holds a list of files and a list of folders."""

    def __init__(self, name, files, folders):
        self.name = name
        self.files = files
        self.folders = folders


def count_files(folder):
    """Return how many files are in folder and every folder inside it."""
    total = len(folder.files)

    for inner in folder.folders:
        total += count_files(inner)

    return total


levels = Folder("levels", ["level1.txt", "level2.txt", "level3.txt"], [])
games = Folder("games", ["snake.py", "pong.py"], [levels])
photos = Folder("photos", ["cat.png", "dog.png"], [])
home = Folder("home", ["notes.txt"], [photos, games])

print(f"files in levels: {count_files(levels)}")
print(f"files in games: {count_files(games)}")
print(f"files in home: {count_files(home)}")
