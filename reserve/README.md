# Reserve scripts

Each folder here (e.g. `reserve/001-name/`) is one complete day: EP.json, R1.json, R2.json, R3.json and
meta.json, written and checked by Claude (policy gate, sources, word counts). They are standalone stories,
not tied to a date. `tools/reserve.py` moves the oldest one into the calendar only when the AI writer
could not produce a day that passed every check. Slot times in meta.json are rewritten when used.
