from dataclasses import dataclass

from comparator import Comparator
from condition import Condition
from operation import Operation


@dataclass
class Instruction:
    value: int
    operation: Operation
    condition: Condition = None

    def checkCondition(self, accumulatorValue: int) -> bool:
        if self.condition is None:
            return True

        match self.condition.comparator:
            case Comparator.GREATER_THAN:
                return accumulatorValue > self.condition.than
            case Comparator.LESS_THAN:
                return accumulatorValue < self.condition.than

    def accumulate(self, accumulatorValue: int) -> int:
        match self.operation:
            case Operation.SUM:
                return accumulatorValue + self.value
            case Operation.SUBTRACTION:
                return self.value - accumulatorValue
