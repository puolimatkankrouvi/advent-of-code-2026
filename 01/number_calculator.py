from dataclasses import dataclass


@dataclass
class NumberCalculator:
    numbers: [int]
    def _determineOccurences(self):
        occurences = {}
        for number in self.numbers:
            key: str = str(number)
            existingOccurence = occurences.get(key)
            if not existingOccurence:
                occurences[key] = 1
            else:
                occurences[key] = existingOccurence + 1
        return occurences

    def determineMostCommonNumbers(self) -> [int]:
        occurences = self._determineOccurences()
        
        mostCommonNumbers: [int] = []

        occurencesDescendingOrder = {key: value for key, value in sorted(occurences.items(), key=lambda item: item[1], reverse= True)}
        for key in occurencesDescendingOrder:
            if len(mostCommonNumbers) == 3:
                break
            number: int = int(key)
            mostCommonNumbers.append(number)

        return mostCommonNumbers

    def determineLeastCommonNumbers(self) -> [int]:
        occurences = self._determineOccurences()
        
        leastCommonNumbers: [int] = []

        occurencesAscendingOrder = {key: value for key, value in sorted(occurences.items(), key=lambda item: item[1], reverse= False)}
        for key in occurencesAscendingOrder:
            if len(leastCommonNumbers) == 3:
                break
            number: int = int(key)
            leastCommonNumbers.append(number)

        return leastCommonNumbers
    
    def multiplyNumbers(self, numbers: int) -> int:
        first: int = numbers[0]
        second: int = numbers[1]
        third: int = numbers[2]
        return first * second * third
