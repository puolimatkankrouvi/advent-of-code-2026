from dataclasses import dataclass


@dataclass
class InputReader:
    fileName: str

    def readNumbers(self) -> [int]:
        with open(self.fileName, 'r') as file:
            # Strip line endings
            lines = [line.strip() for line in file]
        numbers = [int(line) for line in lines]
        return numbers
