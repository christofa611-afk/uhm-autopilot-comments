# Untold History Mysteries: first comments and alerts

Runs every hour on GitHub Actions, free and without Claude.

- Posts the planned first comment (from `comments.json`) under each post once it goes live.
- Tries to publish any post Facebook failed to publish on time.
- Fails if a planned post is missing or late, or if fewer than 30 hours of posts are planned (a sign production has stalled). GitHub then emails you about the failed run.

The `PAGE_TOKEN` repository secret holds either the Page access token or the long-lived Facebook user token that manages the Page. If you ever change your Facebook password or remove the app, the job fails with an auth error. Then save a new Page token under Settings > Secrets and variables > Actions > PAGE_TOKEN.

To stop it: Actions > "First comments and missed-post check" > ... > Disable workflow.

## Running forever

- `render.yml` renders and schedules each day in `days/` up to 28 days ahead.
- When the written days run out, `tools/rerun.py` adds the next day as an "Encore" of an earlier day, cycling through the library in series order, so a slot is never left empty.
- `keepalive.yml` runs weekly: it adds a heartbeat commit if the repo has been quiet for 20+ days (GitHub disables scheduled workflows after 60 quiet days) and re-enables the workflows.
- To add new episodes, put new folders in `days/<date>/`; dates already taken by encores can be overwritten (delete the folder's `rerun.json`).
- Facebook: the Page token must stay valid. If runs fail with an auth error, save a new token under Settings > Secrets and variables > Actions > PAGE_TOKEN.
