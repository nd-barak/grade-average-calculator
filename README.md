# Grade Average Calculator

Calculates a weighted average from grades out of 20 and their coefficients.

## Run the program

Python 3.8 or newer, nothing to install.

```bash
python3 average.py
```

On Windows: `python average.py`.

## How the code works

| Part | Role |
|---|---|
| `read_number()` | Asks for a number and repeats while the input is invalid |
| `calculate_average()` | Adds up the weighted grades with a loop, then divides |
| `main()` | Fills the `grades` and `coefficients` lists, then shows the result |

1. Grades and coefficients are stored in **two lists**. The grade at position 0 goes with the coefficient at position 0.
2. `zip()` goes through both lists at the same time.
3. On each loop, `grade * coefficient` is added to the total points, and `coefficient` to the total coefficients.
4. Average = total points / total coefficients.

`try / except ValueError` stops the program from crashing if you type text instead of a number.

## Example

Grades 15 (coefficient 2) and 9 (coefficient 1):
(15 × 2 + 9 × 1) / (2 + 1) = 39 / 3 = **13.00/20**

## Ideas for improvement

- Add the name of each subject.
- Show a distinction level (Pass, Good, Very good).
