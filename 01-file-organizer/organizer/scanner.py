from pathlib import Path


class DirectoryScanner:
    """Scans a directory and returns all files."""

    def __init__(self, directory: str):
        self.directory = Path(directory)

    def validate_directory(self):
        """Validate that the directory exists."""

        if not self.directory.exists():
            raise FileNotFoundError(
                f"Directory '{self.directory}' does not exist."
            )

        if not self.directory.is_dir():
            raise NotADirectoryError(
                f"'{self.directory}' is not a directory."
            )

    def scan(self, recursive: bool = False):
        """
        Scan the directory and return all files.
        """

        self.validate_directory()

        if recursive:
            files = self.directory.rglob("*")
        else:
            files = self.directory.glob("*")

        file_list = []

        for file in files:
            if file.is_file():

                if file.name.startswith("."):
                    continue

                file_list.append(file)

        return file_list
