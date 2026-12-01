from input_reader import InputReader
from number_calculator import NumberCalculator


def main():
  inputReader = InputReader('example_input.txt')
  numbers = inputReader.readNumbers()
  
  numberCalculator = NumberCalculator(numbers)
  mostCommonNumbers = numberCalculator.determineMostCommonNumbers()

  result = numberCalculator.multiplyNumbers(mostCommonNumbers)
  print(result)

if __name__ == '__main__':
    main()