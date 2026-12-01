from input_reader import InputReader
from number_calculator import NumberCalculator


def main():
  inputReader = InputReader('example_input.txt')
  numbers = inputReader.readNumbers()
  
  numberCalculator = NumberCalculator(numbers)
  leastCommonNumbers = numberCalculator.determineLeastCommonNumbers()

  result = numberCalculator.multiplyNumbers(leastCommonNumbers)
  print(result)

if __name__ == '__main__':
    main()