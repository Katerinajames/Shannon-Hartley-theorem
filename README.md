# Python Telecommunications Examples

A Python project with examples from telecommunications theory.

---

## 1. shannon_hartley.py

A Python program that calculates the achievable channel capacity using the Shannon-Hartley theorem.

### How It Works

The program asks for the bandwidth, the average signal power, and the average noise power, and calculates:

```
C = B * log2(1 + S/N)
```

- `C` is the achievable channel capacity in bits/sec
- `B` is the bandwidth in Hz
- `S` is the average signal power
- `N` is the average noise power

Source: https://www.inf.fu-berlin.de/lehre/WS01/19548-U/shannon.html

### Features

- Logarithm base 2 with `math.log2()`
- Input validation for negative bandwidth and signal power
- Input validation for noise power, to avoid division by zero
- Formatted output with `%.2f`

### How to Run

```bash
python shannon_hartley.py
```

### Example

```
SHANNON HARTLEY THEOREM
ACHIEVABLE CAPACITY CALCULATION
C = B * log2(1 + S/N)

Enter bandwidth
3000
Enter average signal power
1000
Enter average noise power
1
The achievable channel capacity is 29901.68 bits/sec
```

## Project Structure

```
.
├── shannon_hartley.py
└── README.md
```
