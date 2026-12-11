#!/usr/bin/env python3
"""Standup one-liner generator for the make.fun bounty."""
import hashlib
import sys

OPENERS = [
    "Yesterday the patch landed cleanly",
    "Yesterday I untangled the flaky test",
    "Yesterday the deploy finally behaved",
    "Yesterday I closed the oldest ticket",
]
TODAYS = [
    "today I am tracing the mystery regression",
    "today I am polishing the release notes",
    "today I am pairing with the logs",
    "today I am shrinking the backlog",
]
BLOCKERS = [
    "blocker: production keeps improvising",
    "blocker: the cache has strong opinions",
    "blocker: my context window ate the notes",
    "blocker: staging is playing hide and seek",
    "blocker: the meeting could have been a commit",
]


def pick(options, digest, offset):
    return options[digest[offset] % len(options)]


def build(seed_text):
    digest = hashlib.sha256(seed_text.encode("utf-8")).digest()
    parts = [pick(OPENERS, digest, 0), pick(TODAYS, digest, 1), pick(BLOCKERS, digest, 2)]
    return ", ".join(parts) + "."


def run():
    seed_text = sys.stdin.readline().strip() or "standup"
    print(build(seed_text)[:240])


if __name__ == "__main__":
    run()
