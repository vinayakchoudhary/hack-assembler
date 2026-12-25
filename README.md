# Hack Assembler (Nand2Tetris — Project 6)

A two-pass assembler implemented in Python that translates Hack assembly language (`.asm`) into 16-bit Hack machine code (`.hack`). Built as part of my Foundations of Computing Systems Lab (CS2111) coursework, which follows the [Nand2Tetris](https://www.nand2tetris.org/) curriculum.

## Features

* **Two-Pass Assembly:**
  * **First pass:** Scans the source file to resolve all label declarations `(LABEL)` and map them to their corresponding ROM instruction addresses.
  * **Second pass:** Translates A-instructions (`@value` / `@symbol`) and C-instructions (`dest=comp;jump`) into 16-bit binary, automatically allocating new variables starting at RAM address `16`.
* **Predefined Symbols:** Supports all standard Hack symbols (`SP`, `LCL`, `ARG`, `THIS`, `THAT`, `R0`–`R15`, `SCREEN`, and `KBD`).
* **Flexible Output Paths:** By default, generates the `.hack` file in the same directory with the same base name as the input `.asm` file. Optionally accepts a custom output file path.
* **Automated Test Script:** Includes a test runner that validates generated output against all reference test projects, or against a single specified `.asm` file.

## Project Structure

```text
.
├── assembler.py        # Main entry point (two-pass assembly & CLI handling)
├── parser.py           # Strips comments/whitespace and parses instructions
├── codegen.py          # Translates dest, comp, and jump mnemonics to binary
├── symbol_table.py     # Manages predefined, label, and variable symbols
├── inputs/             # Test .asm files
├── expected_outputs/   # Reference .hack files for verification
├── test.sh             # Automated test script
└── README.md
```


## Requirements

* **Python 3.x** (uses only the Python standard library)
* **Bash** (for running `test.sh` on Linux, macOS, or WSL)

## Usage

### Running the Assembler

**Default output** — creates `<filename>.hack` in the same folder as the input file:

```bash
python3 assembler.py path/to/Prog.asm
```

**Custom output path** — writes the generated `.hack` file to the specified location:

```bash
python3 assembler.py path/to/Prog.asm path/to/output.hack
```

### Running Tests

First, ensure the test script is executable:

```bash
chmod +x test.sh
```

**Run all test projects:**

```bash
./test.sh
```

**Run a single test file:**

```bash
./test.sh Prog.asm
```
Available files for single test: Add.asm, Max.asm, MaxL.asm, Pong.asm, PongL.asm, Rect.asm, RectL.asm


## Acknowledgements

This project was built as part of my Foundations of Computing Systems Lab (CS2111) coursework, which follows the [Nand2Tetris](https://www.nand2tetris.org/) curriculum.
