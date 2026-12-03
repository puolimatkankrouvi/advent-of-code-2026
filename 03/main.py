from grid_analyzer import GridAnalyzer
from input_reader import InputReader


def phase1():
    inputReader = InputReader('input.txt')
    gridRows = inputReader.readInput()

    gridAnalyzer = GridAnalyzer(gridRows)
    numberOfSquares = gridAnalyzer.calculateNumberOfSquares()
    print(f"Number of squares: {numberOfSquares}")


def main():
    phase1()

if __name__ == '__main__':
    main()