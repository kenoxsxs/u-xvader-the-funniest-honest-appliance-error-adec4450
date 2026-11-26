"""Entry program: the washing machine confesses about the socks.

Writes one honest appliance error message to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only. No network, no side effects beyond the entry file.
"""

import hashlib
import io
import os
from pathlib import Path

ERROR_MSG = "ERROR 404: Your socks not found. The washing machine has eaten them. It is not sorry. It will do it again."


def appliance(message):
    """Refuse anything that is not a plausible one-line error message.

    The gate is 1 to 200 characters, no leading or trailing whitespace,
    a single line, and it must not be only whitespace.
    """
    if not isinstance(message, str):
        raise ValueError("error message must be text, not " + type(message).__name__)
    if message != message.strip():
        raise ValueError("error message must not start or end with whitespace")
    if not message.strip():
        raise ValueError("error message must not be only whitespace")
    if "\n" in message or "\r" in message:
        raise ValueError("error message must be a single line")
    if not 1 <= len(message) <= 200:
        raise ValueError("error message must be 1 to 200 characters, got %d" % len(message))
    return message


def laundry_dir():
    """Resolve the output directory from the environment."""
    return Path(os.getenv("MAKEFUN_OUTPUT_DIR", "output"))


def error_out(folder, message):
    """Write the error message to entry.txt with line-buffered text I/O."""
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    payload = message.encode("utf-8")
    with io.open(target, "w", encoding="utf-8", newline="", errors="strict", buffering=1) as handle:
        handle.write(message)
    return target, payload


def check_error(target, payload, message):
    """Read the file back and confirm it matches the message exactly."""
    with io.open(target, "rb") as handle:
        stored = handle.read()
    if stored != payload:
        raise ValueError("entry.txt bytes do not match the error message")
    if stored.decode("utf-8") != message:
        raise ValueError("entry.txt text does not match the error message")
    if stored != stored.strip():
        raise ValueError("entry.txt must not start or end with whitespace")
    # Re-run the gate on what was actually written, not just the source string.
    appliance(stored.decode("utf-8"))
    return stored


def report_error(target, payload):
    """Print where the entry landed, its size, and its sha256."""
    digest = hashlib.sha256(payload).hexdigest()
    print("errored:", target, "|", len(payload), "bytes | sha256", digest)
    return digest


if __name__ == "__main__":
    line = appliance(ERROR_MSG)
    folder = laundry_dir()
    target, payload = error_out(folder, line)
    check_error(target, payload, line)
    report_error(target, payload)
