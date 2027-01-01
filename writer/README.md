# Writing new episodes

Scripts live in `days/<YYYY-MM-DD>/` (EP.json, R1.json, R2.json, R3.json, meta.json). GitHub renders, gates and schedules any day within 28 days.

- `common.py`: helpers. `seg(text, shots, ambience, highlights, overlay)` builds one segment; `m(date, key, title, caption, hashtags, pinned_comment)` builds the metadata with the AI disclosure and slot times (SAST 14:30, 18:30, 21:00, 01:30); `write(dir, tag, id, parts, meta)` saves a day.
- `sXeYY.py`: the generator for each written episode, as examples. Run from the repo root: `python3 writer/s5e02.py`.
- `textgate.py days/<date>`: checks the words against the Facebook policy lists in `pipeline/gate.py`. Fix anything it reports.
- Targets: episode 856-900 words in 4 acts (renders 300+ s), Reels 88-110 words, titles 60-90 characters, every video ends with a question, only documented facts (label anything debated).
- Season plans and the date-to-episode calendar are in `plans/`. Season 5 is planned through EP14.
- A written day replaces an encore: if `days/<date>/rerun.json` exists and the day has no `posted.json`, overwrite the folder and delete `rerun.json`.
