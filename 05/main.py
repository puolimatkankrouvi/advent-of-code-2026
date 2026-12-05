from input_reader import InputReader
from instruction import Instruction
from instruction_parser import InstructionParser


def phase1():
    inputReader = InputReader('input.txt')
    instructionInputs: [str] = inputReader.readInput()

    instructionParser = InstructionParser(instructionInputs)
    instructions: [Instruction] = instructionParser.parseInstructions()


def main():
    phase1()

if __name__ == '__main__':
    main()