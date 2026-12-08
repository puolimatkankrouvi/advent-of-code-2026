import { InputReader } from "./input-reader.ts";
import { type Input } from "./input.ts";

/**
 * Move n characters from n'th index to the end in reverse order.
 */
function extendSeed(seed: string, n: number): string {
  const startIndex = n - 1;
  // Substring does not include the end
  const endIndex = startIndex + n;
  let charactersToMove = seed.substring(startIndex, endIndex);
  // Reverse order
  charactersToMove = charactersToMove.split("").reverse().join("");
  seed = seed.concat(charactersToMove);

  return seed;
}

function printPassword(seed: string, input: Input): void {
  const startIndex = input.passwordStart - 1;
  // Force types as numbers
  const endIndex = +startIndex + +input.passwordLength;

  const password = seed.substring(startIndex, endIndex);
  console.info(password);
}

function phase1(input: Input) {
  // Force types as numbers
  const minimumPasswordLength: number =
    +input.passwordStart + +input.passwordLength;

  let seed = input.seed;

  for (let n = 1; seed.length < minimumPasswordLength; n++) {
    seed = extendSeed(seed, n);
  }

  printPassword(seed, input);
}

const inputReader = new InputReader();
const input = inputReader.readInput("my-input.txt");

phase1(input);
