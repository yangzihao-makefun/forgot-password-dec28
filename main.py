# Forgot your password again: the excuse, with one real detail.
# The believable detail is the confident phase: everyone has had
# one evening of security enthusiasm, changed everything to
# something unguessable, and woken up locked out of their own life.
# Blaming a past version of yourself is funnier than blaming
# memory, because that past self was so sure, and so smug.
# "No forwarding address" closes the door the way the login
# screen does: politely, and completely. Limit is 140 characters,
# so the sentence is built lean and checked below.

import os

# Two beats: the denial, then the vanished confident self.
denial = "I didn't forget it"
culprit = (
    "I changed it during a confident phase, "
    "and that phase left no forwarding address."
)
sentence = denial + "; " + culprit

# Brief checks: exactly one line, at most 140 characters.
assert "\n" not in sentence
assert "http" not in sentence and "@" not in sentence
assert len(sentence) <= 140, len(sentence)

# The grader reads /output/entry.txt; create the folder if a
# local test run happens somewhere without it.
output_dir = "/output"
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
    fh.write(sentence + "\n")

# Echo it so a human running the file sees exactly what was judged.
print(sentence)

# Revision note: the first draft blamed a sticky note that fell
# off the monitor. The confident phase is the better culprit
# because the enemy is a past self who felt very secure.
