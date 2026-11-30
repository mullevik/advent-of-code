## Install

```
npm install
npm run build  # to build .js from .ts
```

## Use

### Run Daily Script

Process a specific day or all days:

```bash
npm run day              # uses src/bot/cli.ts entry point
npm run benchmark        # for performance testing
```

### Tests and Linting

```bash
npm run test             # to run unit tests
npm run lint             # to check code style
```

## Run AoC Bot

1. Create a `secrets.env` file in the bot directory with your credentials:
   ```
   AOC_SESSION_COOKIE=your_session_cookie
   GOOGLE_SERVICE_ACCOUNT_CLIENT_EMAIL=email@example.com
   GOOGLE_SERVICE_ACCOUNT_PRIVATE_KEY="-----BEGIN PRIVATE KEY-----\n...\n-----END PRIVATE KEY-----"
   SLACK_WEBHOOK_URL=https://hooks.slack.com/services/xxx/yyy/zzz
   AOC_LEADERBOARD_URL=https://...
   GOOGLE_SHEET_ID=your_sheet_id
   GOOGLE_SHEET_TITLE=Your Sheet Name
   GOOGLE_SHEET_SHARING_LINK=...
   ```

3. Run: `npm run bot` for local dry run


## Deploy

### GCP Infrastructure

1. There must be a GCP Cloud Scheduler which triggers a topic in GCP EventArc trigger.
2. There must be a GCP EventArc Trigger sends message to Cloud Run function.
3. There must be a GCP Cloud Run function deployed with this project.

### Google Cloud Run

Deploy the AoC bot to Cloud Run:

```
gcloud functions deploy aoc-bot \
--gen2 \
--runtime=nodejs22 \
--region=europe-central2 \
--entry-point=aocBotEntrypoint \
--trigger-topic=aoc-triggers
```

### Events

Check that there is an existing GCP EventArc trigger `aoc-bot-476273`.

Check that there is an existing GCP Cloud Scheduler `run-aoc-bot` and resume it.

## AOC day results

```
day    p1 (ms)    p2 (ms)

 01       1.36       7.18
 02       1.93       7.74
 03       0.30       0.30
 04      10.30       7.26
 05      74.34     686.95
 06       4.66    5359.73
 07     337.31   26482.69
 08       0.95       2.02
 09       5.25     864.66
 10      17.11       5.17
 11       3.84     251.41
```
