# Lockout bypass: the attempt counter can be reset through `fails.txt`

**Component:** `safe_chat.py` (`/kod` code check)

## Summary
The code check locks after 3 wrong guesses. Anyone who can write to the counter file can reset that limit.

## Root cause
The failed-attempt counter is stored in `fails.txt`, which is writable by the user running the program, and by anything running with that user's permissions.

An earlier version kept the counter only in memory, so restarting the program cleared the lock. Saving it to a file fixed that bypass, but moved the trust to the file.

## Attack scenario
**Direct (reproduced in the lab):** An attacker with access to the machine deletes `fails.txt`, or sets its value to `0`, and restarts the program. The lock is gone.

**Through an agent (hypothetical, not tested):** The agent in this lab only has a read tool (`read_note`). If a tool that writes or deletes files were added, without path restrictions, an attacker could plant "delete `fails.txt`" in a note the agent reads. If the model followed it, the counter would be reset on the next start.

## Impact
Unlimited guesses, so the secret code can be brute-forced.

## Recommended fix (not implemented)
Keep both the counter and the code check somewhere the user and the agent cannot modify: a separate service or a separate OS account.

These are not enough on their own:
- **Hiding or moving the file:** the path is visible in the source code.
- **Signing the file:** it detects edits, but does not stop deletion.
