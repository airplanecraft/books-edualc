# Edualc · Building a Coding Agent from Scratch

Volume I, checkpoint 3 · Eric W · [Companion repository](https://github.com/airplanecraft/books-edualc/tree/taskflow)

Build a Python assistant that can ask to read a file, verify its request, return evidence and stop. Chapter 4 is read-only. TaskFlow search deliberately includes completed tasks. Explain the bug first.

## Start here

Use Python 3.12 (verified on 3.12.12). All chapter examples use the standard library. Replace `python` with `python3.12` or `py -3.12` as needed. Each chapter has an independent `start` and `end` directory. Do not run the examples in a directory containing real customer data.

1. [TaskFlow](ch01/) · reproduce the incorrect search results.
2. [Chat](ch02/) · inspect a two-turn conversation.
3. [Tools](ch03/) · validate and dispatch a read request.

Run `python -m unittest discover -s tests` at the repository root.

For `python -m edualc.chat --replay` in ch02/end, submit these two lines, one at each prompt:

```text
T1 Login timeout is done. T2 Login button is open. Both match login. Why?
Which of those belongs in my open list?
```

Replay uses a recorded response only for matching input. A script can inspect new local data but cannot demonstrate a new model decision. The recorded request dictionaries show the application input. The gateway also sets max_tokens to 512 and disables thinking. No credentials are included.

Set OFFLINE=1 to avoid paid requests. Live requests require your own key and budget in .env. Never commit credentials.
