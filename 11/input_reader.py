from dataclasses import dataclass


@dataclass
class InputReader:
    fileName: str

    def readInput(self) -> list[str]:
        with open(self.fileName) as file:
            # Strip newlines
            instructionInputs: list[str] = [line.strip() for line in file]
        return instructionInputs