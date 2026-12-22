"""Throwaway bot for testing the Engine end to end: tags, bundle, .env, Stop.

Standard library only, so the Engine has nothing to install. Bump VERSION
together with each new tag so the Engine log shows which tag is running.
"""

import json
import os
import signal
import sys
import threading
from datetime import datetime
from pathlib import Path

VERSION = "v0.0.1"
HEARTBEAT_SECONDS = 10

stopping = threading.Event()


def log(message):
    print(f"[{datetime.now():%H:%M:%S}] settings-test-bot {VERSION}: {message}", flush=True)


def stop(signum, _frame):
    log(f"received signal {signum}, stopping")
    stopping.set()


def log_delivered_settings():
    config_path = Path(__file__).with_name("config.json")
    try:
        config = json.loads(config_path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        log("config.json: not present")
    except (OSError, ValueError):
        log("config.json: could not read settings")
    else:
        if isinstance(config, dict):
            log("config.json: loaded")
            for name, expected in (("store_name", str), ("language", str), ("retries", int)):
                value = config.get(name)
                if type(value) is expected:
                    log(f"{name}: {json.dumps(value, ensure_ascii=False)}")
        else:
            log("config.json: expected a settings object")

    for name in ("SERVICE_URL", "API_TOKEN"):
        log(f"{name}: {'set' if os.environ.get(name) else 'not set'}")


def main():
    signal.signal(signal.SIGTERM, stop)
    signal.signal(signal.SIGINT, stop)

    log("started")
    log(f"python: {sys.executable}")
    log(f"working directory: {os.getcwd()}")
    # Set in the licence's .env (External Files); proves the .env reached the bot.
    log(f"TEST_MESSAGE: {os.environ.get('TEST_MESSAGE', '(not set - check the .env in External Files)')}")
    log_delivered_settings()

    beat = 0
    while not stopping.is_set():
        beat += 1
        log(f"heartbeat {beat}")
        stopping.wait(HEARTBEAT_SECONDS)

    log("stopped cleanly")


if __name__ == "__main__":
    main()
