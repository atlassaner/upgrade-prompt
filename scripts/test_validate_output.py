"""Run: python test_validate_output.py"""
import json
import pathlib
import subprocess
import sys

HOOK = pathlib.Path(__file__).with_name("validate_output.py")


def run(message, **extra):
    data = json.dumps({"last_assistant_message": message, **extra}, ensure_ascii=False).encode()
    r = subprocess.run([sys.executable, str(HOOK)], input=data, capture_output=True, check=True)
    return json.loads(r.stdout)["decision"] if r.stdout.strip() else ""


F = "```\n{}\n```\n"
OK = F.format("Improve [page] for [goal].") + "\n- a\n- b\n- c\n\nFill in: page, goal."
CASES = {
    "valid": (OK, ""),
    "valid non-ASCII, CRLF": (OK.replace("Improve", "Melhore a página “já”").replace("\n", "\r\n"), ""),
    "bullets inside the prompt": (F.format("- a\n- b\n- c\n- d") + "- why", ""),
    "nested fence": ("````\nFix:\n```py\nx = 1\n```\n- a\n- b\n- c\n- d\n````\n- why", ""),
    "links, checkboxes, indexes": (F.format('[a](u) [b](u) [c](u) [d](u) [ ] [x] a[i] ["k"] [1]'), ""),
    "repeated placeholder": (F.format("[name] [name] [name] [name]"), ""),
    "short question": ("Which prompt should I upgrade?", ""),
    "short question, then a hint": ("Which prompt should I upgrade? Paste it here.", ""),
    "4 bullets": (OK.replace("- c", "- c\n- d"), "block"),
    "4 placeholders": (F.format("[file or URL] [goal] [2 examples] [$ budget]"), "block"),
    "no fence": ("Here is your prompt: do it well.", "block"),
    "unclosed fence": ("```\nImprove it.", "block"),
    "36-word question": ("word " * 35 + "word?", "block"),
    "empty": ("", "block"),
}
for name, (message, want) in CASES.items():
    got = run(message)
    assert got == want, f"{name}: wanted {want!r}, got {got!r}"
    print(f"ok  {name}: {got or 'no output'}")
assert run("no fence", stop_hook_active=True) == ""
print("ok  second attempt is let through")
