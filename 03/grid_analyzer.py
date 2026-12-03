from dataclasses import dataclass

from coordinate import Coordinate
from position import isTree


@dataclass
class GridAnalyzer:
    gridRows: [str]

    def findTreeCoordinates(self):
        treeCoordinates: [Coordinate] = []

        for (rowIndex, row) in enumerate(self.gridRows):
            for (columnIndex, position) in enumerate(row):
              if isTree(position):
                treeCoordinates.append(Coordinate(rowIndex, columnIndex))

        return treeCoordinates
        

    def calculateNumberOfSquares(self):
        numberOfSquares: int = 0

        treeCoordinates: [Coordinate] = self.findTreeCoordinates()

        return numberOfSquares