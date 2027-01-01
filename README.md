# Untold History Mysteries: first comments and alerts

Runs every hour on GitHub Actions, free and without Claude.

- Posts the planned first comment (from `comments.json`) under each post once it goes live.
- Tries to publish any post Facebook failed to publish on time.
- Fails if a planned post is missing or late, or if fewer than 30 hours of posts are planned (a sign production has stalled). GitHub then emails you about the failed run.

The `PAGE_TOKEN` repository secret holds either the Page access token or the long-lived Facebook user token that manages the Page. If you ever change your Facebook password or remove the app, the job fails with an auth error. Then save a new Page token under Settings > Secrets and variables > Actions > PAGE_TOKEN.

To stop it: Actions > "First comments and missed-post check" > ... > Disable workflow.


## Running without Claude

- `render.yml` (every 2 hours) renders, gates and schedules each day in `days/` up to 28 days ahead.
- When a date 27 days out has no script, `tools/generate.py` writes one with the free Gemini API (repository secret `GEMINI_API_KEY`), using Wikipedia as its only source and the next topic in `plans/topics.json`. A day is kept only if it passes the policy patterns, structure and length checks, the hook rules, a near-copy check against every earlier day, and a claim-by-claim fact check against the sources (up to 3 revision rounds). Rejections are saved in `gen-reports/`.
- If no day passes, `tools/reserve.py` uses the oldest Claude-checked script in `reserve/`. If the reserve is empty the slot stays empty and the hourly check emails you. Nothing unchecked is posted.
- A generated day that fails the video gate is moved to `gen-reports/rejected/` and that date is written again on the next run.
- `keepalive.yml` runs weekly so GitHub never disables the scheduled workflows.
- The `PAGE_TOKEN` secret is a user token that never expires. Its Page permissions are on Meta's list of permissions that don't lapse with data access, so no renewal is planned. It stops working only if Facebook invalidates it (password change, logging out all sessions, removing the app, losing the Page role); the hourly check then emails you.
