#!/usr/bin/env python3
"""Stop hook for /upgrade-prompt: sends a reply back once if it breaks the output format."""
import json
import re
import sys

FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})[^\n]*\n(.*?)^ {0,3}\1[`~]*[ \t]*$", re.M | re.S)
BULLET = re.compile(r"^\s*(?:[-*+•]|\d+[.)])\s+\S", re.M)
# Skips markdown links, checkboxes, array indexes and JSON strings.
PLACEHOLDER = re.compile(r"(?<![\w\])])\[(?![\"'])([^\[\]\n]*[^\W\d_][^\[\]\n]+|[^\[\]\n]+[^\W\d_][^\[\]\n]*)\](?!\()")


def problems(text):
    text = text.replace("\r\n", "\n").strip()
    blocks = [m.group(2) for m in FENCE.finditer(text)]
    if not blocks:
        if "?" in text and len(text.split()) <= 35:
            return []
        return ["Put the upgraded prompt in one fenced code block."]
    found = []
    bullets = len(BULLET.findall(FENCE.sub("", text)))
    if bullets > 3:
        found.append(f"Use at most 3 explanation bullets, not {bullets}.")
    # A placeholder used twice is still one thing to fill in.
    names = {n.strip().lower() for b in blocks for n in PLACEHOLDER.findall(b)}
    if len(names) > 3:
        found.append(f"Use at most 3 [placeholder] tokens, not {len(names)}.")
    return found


if __name__ == "__main__":
    payload = json.load(sys.stdin.buffer)
    # One retry only, so a prompt that cannot comply does not loop.
    if not payload.get("stop_hook_active"):
        found = problems(payload.get("last_assistant_message") or "")
        if found:
            reason = " ".join(found) + " Send the full corrected reply again, with nothing else."
            print(json.dumps({"decision": "block", "reason": reason}))
