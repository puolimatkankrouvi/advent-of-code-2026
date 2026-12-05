from instruction import Instruction
from instruction_type import InstructionType


def calculateNextValue(value: int, instruction: Instruction):
    match instruction.instructionType:
        case InstructionType.APPEND:
            if value == 0:
                return instruction.value1
            else:
                valueAsString: str = str(value)
                value1AsString: str = str(instruction.value1)
                newValue = valueAsString + value1AsString
                return int(newValue)

        case InstructionType.MULTIPLY:
            if value == 0:
                return 0
            else:
                return value * instruction.value1
        case InstructionType.DIVIDE:
            if value == 0:
                return 0
            else:
                return int(value / instruction.value1)
        case InstructionType.REPLACE:
            valueAsString: str = str(value)
            value1AsString: str = str(instruction.value1)
            value2AsString = str(instruction.value2)
            newValue = valueAsString.replace(value1AsString, value2AsString)
            return int(newValue)
        case InstructionType.OCTAL:
            octalRepresentstion = oct(value)
            return int(octalRepresentstion[2:])
        case InstructionType.BACKSPACE:
            valueAsString: str = str(value)
            if len(valueAsString) == 1:
                return 0
            newValue = valueAsString[:1]
            return int(newValue)