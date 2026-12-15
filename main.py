"""Throwaway bot for testing the Engine end to end: tags, bundle, .env, Stop.

Standard library only, so the Engine has nothing to install. Bump VERSION
together with each new tag so the Engine log shows which tag is running.
"""

import os
import signal
import sys
import threading
from datetime import datetime

VERSION = "v0.0.1"
HEARTBEAT_SECONDS = 10

stopping = threading.Event()


def log(message):
    print(f"[{datetime.now():%H:%M:%S}] settings-test-bot {VERSION}: {message}", flush=True)


def stop(signum, _frame):
    log(f"received signal {signum}, stopping")
    stopping.set()


def main():
    signal.signal(signal.SIGTERM, stop)
    signal.signal(signal.SIGINT, stop)

    log("started")
    log(f"python: {sys.executable}")
    log(f"working directory: {os.getcwd()}")
    # Set in the licence's .env (External Files); proves the .env reached the bot.
    log(f"TEST_MESSAGE: {os.environ.get('TEST_MESSAGE', '(not set - check the .env in External Files)')}")

    beat = 0
    while not stopping.is_set():
        beat += 1
        log(f"heartbeat {beat}")
        stopping.wait(HEARTBEAT_SECONDS)

    log("stopped cleanly")


if __name__ == "__main__":
    main()
