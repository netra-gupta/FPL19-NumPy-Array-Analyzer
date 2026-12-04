# FPL19: NumPy Array Analyzer

## Description
A Python program that reads integers, creates a NumPy array, reports maximum, minimum and mean, selects elements at indices 1, 3, 5, ... using slicing, and adds 5 to every element using NumPy vectorization.

## Requirements
- Python 3
- NumPy
- Matplotlib (only needed to regenerate the chart)

Install dependencies:
```bash
pip install numpy matplotlib
```

## Run the program
```bash
python main.py
```

Input format:
- First line: `n`
- Second line: `n` space-separated integers

## Sample test cases
The `samples/` folder contains three input/output pairs. Sample 2 includes negative numbers and zero.

## Chart
`charts/array_comparison.png` compares Sample 2's original array with the array after adding 5.

To regenerate it:
```bash
python generate_chart.py
```
