# tag-test-bot

Throwaway bot for testing the TJM Engine with a GitHub licence. Standard library
only. It logs its version, whether the `.env` reached it, and a heartbeat every
10 seconds until Stop is pressed.

## Set up a licence

1. Create a GitHub licence pointing at this repo and pick a tag, e.g. `v0.0.1`.
2. On **External Files**, upload a file named `.env` at the root with the contents
   of `.env.example`.
3. Download the Engine, press **Start automation**. The log should show:
   - `tag-test-bot v0.0.1: started`
   - `TEST_MESSAGE: hello from the Hub .env`
   - a heartbeat every 10 seconds
4. Press **Stop**: the log should end with `stopped cleanly`.

## Test a new tag

1. Change `VERSION` in `main.py` to `v0.0.2`, commit, and push.
2. `git tag v0.0.2 && git push origin v0.0.2`
3. Move the licence to `v0.0.2`, sync, and start again. The log should say `v0.0.2`.
