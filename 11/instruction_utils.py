from re import Match

from comparator import Comparator


def getIntFromGroup(match: Match[str], groupIndex: int) -> int:
    value: str = match.groups()[groupIndex]
    return int(value)

def getComparatorFromGroup(conditionMatch: Match[str], groupIndex: int) -> Comparator:
    greaterOrLargerSign: str = conditionMatch.groups()[groupIndex]
    comparator: Comparator = Comparator.GREATER_THAN if greaterOrLargerSign == '>' else Comparator.LESS_THAN
    return comparator
