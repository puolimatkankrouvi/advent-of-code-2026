import * as fs from "node:fs";
import { type Input } from "./input.ts";

export class InputReader {
  public readInput(fileName: string): Input {
    const lines: ReadonlyArray<string> = this.readLines(fileName);

    const input: Input = {
      seed: this.readValue<string>(lines[0], "Seed"),
      passwordStart: this.readValue<number>(lines[1], "Password start"),
      passwordLength: this.readValue<number>(lines[2], "Password length"),
    };

    return input;
  }

  private readLines(fileName: string): ReadonlyArray<string> {
    const file = fs.readFileSync(fileName, { encoding: "utf-8", flag: "r" });
    const lines = file.split(/\r?\n/);

    return lines;
  }

  private readValue<T>(line: string, instruction: string): T {
    const parts = line.split(`${instruction}: `);
    return parts[1] as unknown as T;
  }
}
