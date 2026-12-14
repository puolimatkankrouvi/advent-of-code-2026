from re import Match, search

from comparator import Comparator
from condition import Condition
from instruction import Instruction
from instruction_utils import getComparatorFromGroup, getIntFromGroup
from operation import Operation


class InstructionFactory:

    conditionRegex: str = r".* if acc ([<>]) (-?\d+)"

    sumRegex: str = r"acc = acc \+ (-?\d+).*"
    subtractionRegex: str = r"acc = (-?\d+) - acc*"


    def _parseCondition(self, instructionInput: str) -> Condition | None:
        conditionMatch: Match[str] | None = search(self.conditionRegex, instructionInput)

        if conditionMatch:
            comparator: Comparator = getComparatorFromGroup(conditionMatch, 0)
            than: int = getIntFromGroup(conditionMatch, 1)
            return Condition(than, comparator)

        return None

    def _parseInstruction(self, instructionInput: str, condition: Condition | None):
        sumMatch: Match[str] | None = search(self.sumRegex, instructionInput)
        if sumMatch:
            value: int = getIntFromGroup(sumMatch, 0)
            return Instruction(value, Operation.SUM, condition)

        substractionMatch: Match[str] | None = search(self.subtractionRegex, instructionInput)
        if substractionMatch:
            value: int = getIntFromGroup(substractionMatch, 0)
            return Instruction(value, Operation.SUBTRACTION, condition)

        raise ValueError('Matched neither sum or substraction')



    def create(self, instructionInput: str) -> Instruction:
        condition: Condition | None = self._parseCondition(instructionInput)

        instruction: Instruction = self._parseInstruction(instructionInput, condition)

        return instruction
