# 📘 Assignment: Testing Your Python Code

## 🎯 Objective

Learn how to write and run automated tests with Python's built-in `unittest` module. Over four weeks, you will check that small functions work for typical inputs and edge cases, use a failing test to find a bug, and improve your tests as the code changes.

## 📝 Tasks

### 🛠️ Write Your First Test

#### Description

Create a file named `test_starter_code.py`. Import `is_even` from `starter_code.py` and write a `unittest.TestCase` class with tests for an even and an odd number.

#### Requirements
Completed program should:

- Import the function from `starter_code.py`.
- Use `unittest.TestCase` and `assertEqual` to check the results.
- Run with `python -m unittest -v` and show both tests passing.

### 🛠️ Check Typical and Edge Cases

#### Description

Add tests for `count_vowels`. Check ordinary text, text with uppercase vowels, and an empty string. Run the tests and make sure they check the expected count.

#### Requirements
Completed program should:

- Include at least three tests for `count_vowels`.
- Check that uppercase and lowercase vowels are counted.
- Check that an empty string has zero vowels.

### 🛠️ Find and Fix a Bug

#### Description

Write tests for `is_passing` using scores below, at, and above the passing score. The passing score is 60. One test should fail at first; use it to find and fix the bug in `starter_code.py`.

#### Requirements
Completed program should:

- Check scores of 59, 60, and 61.
- Expect a score of 60 or higher to pass.
- Make the smallest code change needed to fix the function.
- Run the full test suite again and confirm all tests pass.

### 🛠️ Build a Small Test Suite

#### Description

Choose a small function you have written in class (or ask your teacher to provide one). Add tests for a typical input, a boundary or edge case, and an input that should produce a different result. Share one example of a bug or incorrect assumption your tests helped catch.

#### Requirements
Completed program should:

- Include at least three clear tests for the chosen function.
- Use descriptive test method names and meaningful expected results.
- Run all tests together with `python -m unittest -v`.
- Briefly explain what the tests check and what you learned from a failure, if one occurred.
