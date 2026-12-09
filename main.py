"""The One-Sentence Office Joke-Off — gate program (standard library only).

make.fun runs this in a sandbox with no network, 60 seconds.
It writes one original office-life joke (a single sentence, under
200 characters) to /output/entry.txt and prints that path.
"""
import os

JOKE = "I put 'per my last email' in my will so my coworkers can keep hearing from me after I'm gone."

# Self-check against the gate: entry.txt must be UTF-8 text of 1-199
# characters, not only whitespace, and this entry is one sentence.
assert 1 <= len(JOKE) <= 199, "joke must be 1-199 characters"
assert JOKE.strip() == JOKE, "joke must not have leading or trailing whitespace"
assert JOKE.count(".") == 1, "joke must be a single sentence"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
out = os.path.join(out_dir, "entry.txt")
with open(out, "w", encoding="utf-8") as f:
    f.write(JOKE)
print(out)
