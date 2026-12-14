from input_reader import InputReader
from instruction import Instruction
from instruction_factory import InstructionFactory

INITIAL_ACCUMULATOR_VALUE = 2026


def phase1():
    inputReader: InputReader = InputReader('my_input.txt')
    instructionInputs: list[str] = inputReader.readInput()

    instructionFactory: InstructionFactory = InstructionFactory()

    instructions: list[Instruction] = [instructionFactory.create(instructionInput) for instructionInput in instructionInputs]

    accumulatorValue: int = INITIAL_ACCUMULATOR_VALUE
    for instruction in instructions:
        if instruction.checkCondition(accumulatorValue):
            accumulatorValue = instruction.accumulate(accumulatorValue)

    print(accumulatorValue)


def main():
    phase1()

if __name__ == '__main__':
    main()