"""Trace two requests offline, using your own pair of tickets.
Book: Chapter 2, section 2.1
Run: python solutions/ch02_ex1.py
"""
from pathlib import Path
import sys
import subprocess

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ch02" / "end"))
from edualc.chat import build_messages

messages = build_messages(input("First question with two ticket IDs: "))
messages.append({"role": "assistant", "content": "Local example reply."})
messages.append({"role": "user", "content": input("Refer to the tickets without naming them: ")})
for message in messages:
    print(message["role"], message["content"])

result = subprocess.run([sys.executable, "-m", "edualc.chat", "--replay"],
                        cwd=Path(__file__).resolve().parents[1] / "ch02/end",
                        input=messages[1]["content"] + "\n" + messages[-1]["content"] + "\n",
                        text=True, capture_output=True)
assert result.returncode == 1 and result.stderr.strip() == "Recording mismatch. No request sent.", result
print(result.stderr.strip())
