# Task 1: Define Interfaces

Tool: Python, VS Code.
AI help: Claude.

Run: python read.py

Steps:
Read CSV, check each row, save output.csv.

Limitations:
Simulated data; checks only value and threshold for errors.

Tests (SAMPLE-0001)

1. Normal:
   Expected: OK
   Observed: OK
   Proof: test1-normal

2. Empty value:
   Expected: Missing or wrong data
   Observed: Missing or wrong data
   Proof: test2-empty

3. Value "abc":
   Expected: Missing or wrong data
   Observed: Missing or wrong data
   Proof: test3-wrong