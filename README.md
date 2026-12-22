# Edualc · Building a Coding Agent from Scratch

Volume I · Chapter 3 checkpoint · Eric W

Use Python 3.12 (verified on 3.12.12). All chapter examples use the standard library. Replace `python` with `python3.12` or `py -3.12` as needed. Each chapter has an independent `start` and `end` directory. Do not run the examples in a directory containing real customer data.

1. [Ticket desk](ch01/) · reproduce the wrong order.
2. [Chat](ch02/) · inspect a two-turn conversation.
3. [Tools](ch03/) · validate and dispatch a read request.

From the repository root, run `python -m unittest discover -s tests`.

For `python -m edualc.chat --replay` in ch02/end, submit these two lines, one at each prompt:

```text
Why does A10 come before A2 when the tickets are sorted as text?
What if we compare the numbers on those same two tickets?
```

Replay uses a recorded response only for matching input. A script can inspect new local data but cannot demonstrate a new model decision. The recorded request dictionaries show the application input. The gateway also sets max_tokens to 512 and disables thinking. No credentials are included.

Copy .env.example to .env only for optional paid requests. Keep your key private. OFFLINE=1 disables live requests.

[MIT License](LICENSE) for the example code. Book text and artwork are excluded. See [errata](ERRATA.md).
