#!/usr/bin/env python3
"""Find [DM SECRET] content that leaked into a text meant for players.

In the campaign files, [DM SECRET] covers from the marker to the end of its line;
the rest of each file is public. The player text leaks a secret when it contains:
  - the marker itself;
  - a secret name: a capitalized word of 3+ letters, inside a secret, that never
    appears in the public text;
  - a secret phrase: 4 consecutive words of a secret that never appear in that
    order in the public text.
Text in square brackets (citations, markers) is ignored when comparing words.

Usage: check_leaks.py PLAYER_TEXT CAMPAIGN_FILE [CAMPAIGN_FILE ...]
Exit codes: 0 no leak found, 1 leaks found, 2 usage or read error.
Standard library only, no network, no writes.

shortcut: exact word matching only, so paraphrases pass; words that start a
sentence inside a secret are not taken as names. Upgrade if tests show misses.
"""
import argparse
import re
import sys

MARKER = "[DM SECRET]"
PHRASE_LEN = 4
BRACKETS = re.compile(r"\[[^\]]*\]")
WORD = re.compile(r"[^\W_]+(?:['’][^\W_]+)*")


def words(text):
    return [m.group() for m in WORD.finditer(BRACKETS.sub(" ", text))]


def phrases(word_list):
    low = [w.lower() for w in word_list]
    return {" ".join(low[i:i + PHRASE_LEN]) for i in range(len(low) - PHRASE_LEN + 1)}


def names(secret):
    """Capitalized words of 3+ letters that do not open a sentence."""
    found = set()
    text = BRACKETS.sub(" ", secret)
    for m in WORD.finditer(text):
        before = text[:m.start()].rstrip()
        opens_sentence = not before or before[-1] in ".!?:;|"
        token = m.group()
        if token[0].isupper() and len(token) >= 3 and not opens_sentence:
            found.add(token)
    return found


def load_secrets(paths):
    """Return (secrets, public_words, public_phrases); secrets are (where, text)."""
    secrets, public_lines = [], []
    for path in paths:
        with open(path, encoding="utf-8") as f:
            for number, line in enumerate(f, 1):
                head, sep, tail = line.partition(MARKER)
                public_lines.append(head)
                if sep:
                    secrets.append((f"{path}:{number}", tail.replace(MARKER, " ")))
    public_words, public_phrases = set(), set()
    for line in public_lines:
        w = words(line)
        public_words.update(x.lower() for x in w)
        public_phrases.update(phrases(w))
    return secrets, public_words, public_phrases


def find_leaks(player_text, secrets, public_words, public_phrases):
    """Return (player_line, kind, term, secret_location) for each leak."""
    targets = {}  # (kind, term) -> first secret location, so each term is reported once
    for where, secret in secrets:
        for name in names(secret):
            if name.lower() not in public_words:
                targets.setdefault(("name", name.lower()), where)
        for phrase in phrases(words(secret)) - public_phrases:
            targets.setdefault(("phrase", phrase), where)
    leaks = []
    # shortcut: matched line by line, so a phrase broken across a line wrap is missed
    for number, line in enumerate(player_text.splitlines(), 1):
        if MARKER in line:
            leaks.append((number, "marker", MARKER, "-"))
        w = words(line)
        line_words = {x.lower() for x in w}
        line_phrases = phrases(w)
        for (kind, term), where in targets.items():
            hit = term in line_words if kind == "name" else term in line_phrases
            if hit:
                leaks.append((number, kind, term, where))
    return leaks


def main():
    # Windows consoles default to a legacy code page: always write UTF-8
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("player_text", help="text meant for players")
    parser.add_argument("campaign_files", nargs="+", help="files with [DM SECRET] lines")
    args = parser.parse_args()
    try:
        with open(args.player_text, encoding="utf-8") as f:
            player_text = f.read()
        secrets, public_words, public_phrases = load_secrets(args.campaign_files)
    except OSError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    if not secrets:
        print(f"warning: no {MARKER} found in the campaign files", file=sys.stderr)
    leaks = find_leaks(player_text, secrets, public_words, public_phrases)
    for number, kind, term, where in leaks:
        print(f"{args.player_text}:{number}: secret {kind} \"{term}\" (from {where})")
    if leaks:
        print(f"{len(leaks)} possible leak(s): rewrite those lines without the secret")
        return 1
    print(f"OK: no {MARKER} content found ({len(secrets)} secrets checked)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
