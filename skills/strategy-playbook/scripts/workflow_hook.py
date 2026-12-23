#!/usr/bin/env python3
"""Inject the reusable extraction and closeout workflow for matching prompts."""

import json
import re
import sys


def hook(payload):
    prompt = payload.get("prompt", "")
    if not isinstance(prompt, str):
        return None
    explicit = re.search(r"\b(?:strategy-playbook|shopify-ecom|book-to-skill)\b", prompt, re.I)
    reusable = re.search(r"\b(?:playbooks?|reusable|into\s+(?:a\s+)?skill)\b", prompt, re.I)
    source = re.search(r"https?://|\b(?:books?|videos?|transcripts?|sources?|strateg(?:y|ies))\b",
                       prompt, re.I)
    video_link = re.search(r"https?://(?:www\.)?(?:youtube\.com/|youtu\.be/)", prompt, re.I)
    if not explicit and not (reusable and source) and not video_link:
        return None
    return {"hookSpecificOutput": {
        "hookEventName": "UserPromptSubmit",
        "additionalContext": (
            "<strategy-playbook-workflow>\n"
            "For this source-to-playbook or reusable strategy request, read "
            "~/.codex/skills/strategy-playbook/SKILL.md "
            "(Claude equivalent: ~/.claude/skills/strategy-playbook/SKILL.md). "
            "Before finishing, execute references/closeout.md: record evidence coverage, "
            "append experience, improve rules only from observed evidence, refresh the "
            "generated-skill catalog, and validate the diff. Keep raw sources and "
            "private product applications local. Follow the user's current scope.\n"
            "</strategy-playbook-workflow>"
        ),
    }}


def main():
    try:
        payload = json.load(sys.stdin)
    except (json.JSONDecodeError, UnicodeError):
        return
    if isinstance(payload, dict):
        output = hook(payload)
        if output:
            print(json.dumps(output))


if __name__ == "__main__":
    main()
