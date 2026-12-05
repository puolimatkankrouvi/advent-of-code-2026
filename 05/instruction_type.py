from enum import Enum


class InstructionType(Enum):
    APPEND = 1,
    MULTIPLY = 2,
    DIVIDE = 3,
    REPLACE = 4,
    OCTAL = 5,
    BACKSPACE = 6