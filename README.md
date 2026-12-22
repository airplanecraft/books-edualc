# Edualc · Building a Coding Agent from Scratch

Volume I, checkpoint 1 · Eric W · [Companion repository](https://github.com/airplanecraft/books-edualc/tree/taskflow)

Build a Python assistant that can ask to read a file, verify its request, return evidence and stop. Chapter 4 is read-only. TaskFlow search deliberately includes completed tasks. Explain the bug first.

## Start here

Use Python 3.12 (verified on 3.12.12). All chapter examples use the standard library. Replace `python` with `python3.12` or `py -3.12` as needed. Each chapter has an independent `start` and `end` directory. Do not run the examples in a directory containing real customer data.

1. [TaskFlow](ch01/) · reproduce the incorrect search results.

Run `python -m unittest discover -s tests` at the repository root.
