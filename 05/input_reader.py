from dataclasses import dataclass


@dataclass
class InputReader:
    fileName: str

    def readInput(self) -> [str]:
        with open(self.fileName) as file:
            instructionInputs: [str] = file.read().split(' ')
        return instructionInputs