"""Prompt hook (Claude/Codex UserPromptSubmit + AntiGravity PreInvocation):
on a research request, remind the agent of the Research rule in global instructions.
"""
import json
import re
import sys

# Trigger on research/investigation requests.
WORDS = re.compile(r"\b(research|investigat)", re.IGNORECASE)
NOTE = (
    "Research request detected. Follow the Research rule in global instructions (Clarity & Epistemics): "
    "research broadly - everything relevant online (other projects' code and docs, issues and discussions, "
    "tests and benchmarks) plus locally available implementations, and test variants when evidence is thin. "
    "Cross-check the sources, synthesize, and bring the best option with evidence; mark verified vs believed. "
    "Never hand the owner a technical decision."
)


def main():
    try:
        data = json.loads(sys.stdin.buffer.read().decode("utf-8") or "{}")
    except (ValueError, UnicodeError):
        data = {}
    if not isinstance(data, dict):
        data = {}

    is_agy = data.get("hookEventName") == "PreInvocation"
    if is_agy:
        if data.get("invocationNum", 1) != 1:
            sys.stdout.buffer.write(b"{}")
            return
        prompt = data.get("lastUserInput", "") or ""
        out = {"injectSteps": [{"systemMessage": {"systemMessage": NOTE}}]} if WORDS.search(prompt) else {}
        sys.stdout.buffer.write(json.dumps(out, ensure_ascii=False).encode("utf-8"))
        return

    prompt = data.get("prompt", "") or ""
    if WORDS.search(prompt):
        out = {"hookSpecificOutput": {"hookEventName": "UserPromptSubmit", "additionalContext": NOTE}}
        sys.stdout.buffer.write(json.dumps(out, ensure_ascii=False).encode("utf-8"))


if __name__ == "__main__":
    main()
