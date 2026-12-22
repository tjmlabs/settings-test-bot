# settings-test-bot

Throwaway bot for testing the TJM Engine and settings forms with a GitHub licence.
The bot script uses the standard library. It logs its version, the QA values for
`store_name`, `language`, and `retries` from `config.json` when available, and
whether `SERVICE_URL` and `API_TOKEN` are set. It prints a heartbeat every 10
seconds until Stop is pressed.

## Branches

- `main` (tag `v0.0.1`): the plain bot, no settings schema.
- `try-settings-schema`: adds a settings schema for settings forms:
  - `settings.py`: the settings model (`store_name`, `retries`, secret `API_TOKEN`).
  - `config.schema.json`: the schema made from that model. The Hub reads it.
  - `.github/workflows/settings-schema.yml`: checks that the two files match.

## Set up a licence

1. Create a GitHub licence pointing at this repo and pick a tag, e.g. `v0.0.1`,
   or the `try-settings-schema` branch to test settings forms.
2. On **External Files**, upload a file named `.env` at the root with the contents
   of `.env.example`.
3. Download the Engine, press **Start automation**. The log should show:
   - `settings-test-bot v0.0.1: started` (`tag-test-bot v0.0.1: started` on `main` and tag `v0.0.1`)
   - `TEST_MESSAGE: hello from the Hub .env`
   - a heartbeat every 10 seconds
4. Press **Stop**: the log should end with `stopped cleanly`.

## Test a new tag

1. Change `VERSION` in `main.py` to `v0.0.2`, commit, and push.
2. `git tag v0.0.2 && git push origin v0.0.2`
3. Move the licence to `v0.0.2`, sync, and start again. The log should say `v0.0.2`.

## Change a setting

1. Edit `settings.py`.
2. Make the schema again so `config.schema.json` matches the model.
3. Commit both files together. If they don't match, the settings-schema check fails.
