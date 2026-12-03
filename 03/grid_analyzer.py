from dataclasses import dataclass

from coordinate import Coordinate
from position import isTree


@dataclass
class GridAnalyzer:
    gridRows: [str]

    _lastRowIndex: int = 0
    _lastColumnIndex: int = 0

    def findTreeCoordinates(self):
        treeCoordinates: [Coordinate] = []

        for (rowIndex, row) in enumerate(self.gridRows):
            for (columnIndex, position) in enumerate(row):
              if isTree(position):
                treeCoordinates.append(Coordinate(rowIndex, columnIndex))

        _lastRowIndex = rowIndex
        _lastColumnIndex = columnIndex

        return treeCoordinates
        

    def calculateNumberOfSquares(self):
        numberOfSquares: int = 0

        treeCoordinates: [Coordinate] = self.findTreeCoordinates()

        return numberOfSquares