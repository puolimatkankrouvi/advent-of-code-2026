from dataclasses import dataclass

from comparator import Comparator


@dataclass
class Condition:
    than: int = 0
    comparator: Comparator = None
