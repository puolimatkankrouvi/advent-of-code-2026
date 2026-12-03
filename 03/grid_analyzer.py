from dataclasses import dataclass

from position import isTree


@dataclass
class GridAnalyzer:
    gridRows: [str]

    def getPosition(self, rowIndex: int, columnIndex: int):
        return self.gridRows[rowIndex][columnIndex]
        

    def calculateNumberOfSquares(self):
        numberOfSquares: int = 0

        _lastRowIndex = len(self.gridRows)
        _lastColumnIndex = len(self.gridRows[1])

        # Loop positions as top left of square
        for (rowIndex, row) in enumerate(self.gridRows):
            for (columnIndex, topLeftCandidatePosition) in enumerate(row):
                # Don't loop last row and last column, they cannot be top left
                if (rowIndex == _lastRowIndex) or (columnIndex == _lastColumnIndex):
                    continue
                # Current position is not tree
                if not isTree(topLeftCandidatePosition):
                    continue

                # Get maximum square size
                squareSize: int = _lastRowIndex - 1 - max(rowIndex, columnIndex)
                # Check squares from big to small
                while squareSize > 0:
                    topRightPositionIsTree: bool = isTree(self.getPosition(rowIndex, columnIndex + squareSize))

                    bottomRightPositionIsTree: bool = isTree(self.getPosition(rowIndex + squareSize, columnIndex + squareSize))

                    bottomLeftPositionIsTree: bool = isTree(self.getPosition(rowIndex + squareSize, columnIndex))

                    if topRightPositionIsTree and bottomRightPositionIsTree and bottomLeftPositionIsTree:
                        # Found square
                        numberOfSquares += 1
                    squareSize -= 1

        return numberOfSquares