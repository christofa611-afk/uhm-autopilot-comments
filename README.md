# Untold History Mysteries: first comments and alerts

Runs every hour on GitHub Actions, free and without Claude.

- Posts the planned first comment (from `comments.json`) under each post once it goes live.
- Fails if a planned post is missing, didn't publish on time, or if nothing is planned for the next 24 hours. GitHub then emails you about the failed run.

The `PAGE_TOKEN` repository secret holds either the Page access token or the long-lived Facebook user token that manages the Page. If you ever change your Facebook password or remove the app, the job fails with an auth error. Then save a new Page token under Settings > Secrets and variables > Actions > PAGE_TOKEN.

To stop it: Actions > "First comments and missed-post check" > ... > Disable workflow.
