from dataclasses import dataclass


@dataclass
class GridAnalyzer:
    gridRows: [str]

    _lastRowIndex: int = 0
    _lastColumnIndex: int = 0

    def determineLastRowAndColumnIndexes(self):
        _lastRowIndex = len(self.gridRows)
        _lastColumnIndex = len(self.gridRows[1])
        print(_lastRowIndex)
        print(_lastRowIndex)
        

    def calculateNumberOfSquares(self):
        numberOfSquares: int = 0

        self.determineLastRowAndColumnIndexes()

        return numberOfSquares