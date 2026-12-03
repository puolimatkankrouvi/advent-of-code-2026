from dataclasses import dataclass


@dataclass
class InputReader:
    fileName: str

    def readInput(self) -> [str]:
        with open(self.fileName) as file:
            # Strip newlines
            gridRows = [line.strip() for line in file]
        return gridRows