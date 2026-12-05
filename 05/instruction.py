from dataclasses import dataclass

from instruction_type import InstructionType


@dataclass
class Instruction:
    instructionType: InstructionType 
    value1: int = None
    value2: int = None