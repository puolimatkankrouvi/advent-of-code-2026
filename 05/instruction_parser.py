from dataclasses import dataclass

from instruction import Instruction
from instruction_type import InstructionType


@dataclass
class InstructionParser:
    instructionInputs: [str]


    def _splitAndRemoveBrackets(self, instructionInput: str) -> [str]:
        instructionCharacters = list(instructionInput)
        # Filter brackets
        filtered = [character for character in instructionCharacters if character != '[' and character != ']']
        return filtered

    def _parseMultiply(self, instructionInput: str) -> Instruction:
        parts = self._splitAndRemoveBrackets(instructionInput)
        value1 = int(parts[1])
        return Instruction(InstructionType.MULTIPLY, value1)

    def _parseDivide(self, instructionInput: str) -> Instruction:
        parts = self._splitAndRemoveBrackets(instructionInput)
        value1 = int(parts[1])
        return Instruction(InstructionType.DIVIDE, value1)
    
    def _parseReplace(self, instructionInput: str) -> Instruction:
        parts = self._splitAndRemoveBrackets(instructionInput)
        value1 = int(parts[0])
        value2 = int(parts[3])
        return Instruction(InstructionType.REPLACE, value1, value2)

    def _parseOctal(self, instructionInput: str) -> Instruction:
        return Instruction(InstructionType.OCTAL)

    def _parseBackspace(self, instructionInput: str) -> Instruction:
        return Instruction(InstructionType.BACKSPACE)

    def _parseAppend(self, instructionInput: str) -> Instruction:
        parts = self._splitAndRemoveBrackets(instructionInput)
        value1 = int(parts[0])
        return Instruction(InstructionType.APPEND, value1)


    def parseInstructions(self) -> [Instruction]:
        instructions = []
        for instructionInput in self.instructionInputs:
            if "*" in instructionInput:
                instructions.append(self._parseMultiply(instructionInput))
            elif '/' in instructionInput:
                instructions.append(self._parseDivide(instructionInput))
            elif '->' in instructionInput:
                instructions.append(self._parseReplace(instructionInput))
            elif 'oct' in instructionInput:
                instructions.append(self._parseOctal(instructionInput))
            elif 'bksp' in instructionInput:
                instructions.append(self._parseBackspace(instructionInput))
            # Assume append
            else:
                instructions.append(self._parseAppend(instructionInput))

        return instructions