
# Worst Calculator Ever

A calculator if Lucifer wrote it himself.
Efficiency is not a design goal.

## Requirements

- Python 3.8 or newer
- A considerable amount of patience
- Sufficient RAM and disk space

## Usage

### 1. Generate main.py

```sh
python3 generator.py
```

This creates `main.py`.

Every generation produces independently randomized question orders.

### 2. Run the calculator ...if your machine can handle it

```sh
python3 main.py
```

### 3. Answer the questions

The calculator will:

1. Ask for the first number.
2. Ask for the second number.
3. Ask whether you want a third number.
4. Ask whether you want a fourth number.
5. Ask which mathematical operation to perform between each pair of numbers.
6. Display the result.

All number candidates range from 0 to 99999, with `1` always checked first.

## Available Operations

| Operation | Description |
|---|---|
| Addition | Adds two numbers |
| Subtraction | Subtracts two numbers |
| Multiplication | Multiplies two numbers |
| Division | Divides two numbers |
| Modulo | Calculates the remainder |
| Exponentiation | Raises one number to a power |

## Regeneration

Regenerate the calculator whenever you want:

```sh
python3 generator.py
```

This changes the randomized question order.

## Project Structure

```text
worst-ever-calculator/
├── LICENSE
├── README.md
└── generator.py
```

## Warning

This project intentionally generates extremely bloated Python source code.

Execution and parsing may consume substantial amounts of RAM and CPU resources.

Do not expect reasonable performance.

## Philosophy

Why calculate efficiently when you can ask 99,999 questions first?

---

Made for absolutely no good reason.
