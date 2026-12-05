from itertools import product

from calculation_utils import calculateNextValue
from input_reader import InputReader
from instruction import Instruction
from instruction_parser import InstructionParser


def calculateNumber(instructionChain):
    number: int = 0
    for instruction in instructionChain:
        number = calculateNextValue(number, instruction)
    return number

def calculateNumbers(usedNumbers: {int}, instructionsProduct):
    for instructionChain in instructionsProduct:
        try:
            number = calculateNumber(instructionChain)
        except TypeError:
            print('Type Error occured')
            continue
        except ValueError:
            print('Value Error occured')
            continue
        usedNumbers[str(number)] = number
    return usedNumbers


def phase1():
    inputReader = InputReader('input.txt')
    instructionInputs: [str] = inputReader.readInput()

    instructionParser = InstructionParser(instructionInputs)
    instructions: [Instruction] = instructionParser.parseInstructions()

    usedNumbers = {}

    instructionsProductOfOne: [Instruction] = list(product(instructions, repeat= 1))
    usedNumbers = calculateNumbers(usedNumbers, instructionsProductOfOne)
    instructionsProductOfTwo: [Instruction] = list(product(instructions, repeat= 2))
    usedNumbers = calculateNumbers(usedNumbers, instructionsProductOfTwo)
    instructionsProductOfThree: [Instruction] = list(product(instructions, repeat= 3))
    usedNumbers = calculateNumbers(usedNumbers, instructionsProductOfThree)

    result = 0
    for usedNumber in usedNumbers:
        result = result + int(usedNumber)

    print(result)
    


def main():
    phase1()

if __name__ == '__main__':
    main()