#!/usr/bin/env python3
"""Check Kling anime prompts against the kling-anime section spec.

Usage: lint_prompt.py PROMPT.md [PROMPT.md ...]
Prints ERROR and WARN lines per file. Exits 1 when any file has an ERROR.
"""
import re
import sys

SECTIONS = (
	("START FRAME RULE", False),
	("SCENE CONTEXT", True),
	("CHARACTERS", True),
	("LOCATION MAP", True),
	("FIRST FRAME", True),
	("OPTICS", False),
	("CAMERA LIFE", True),
	("SHOTS", True),
	("PHYSICS", True),
	("LIGHTING", True),
	("AUDIO", True),
	("STYLE", True),
	("QUALITY", True),
	("POSITIVE CONSTRAINTS", True),
	("LEAVE OUT", False),
)
MIN_SECONDS, MAX_SECONDS = 3, 45
SHEET_SECONDS = 2  # extra clip length that a reference sheet uses up before the film starts
MAX_TOKENS = 16_000

TIME = r"(\d+:\d{2}(?:\.\d+)?|\d+(?:\.\d+)?)"
SHOT_RANGE = re.compile(rf"^\W*(?:shot\s*\d+\W*)?{TIME}\s*s?\s*[-–—]\s*{TIME}", re.I)
DURATION = re.compile(r"(\d+(?:\.\d+)?)[- ]second", re.I)
CHARACTER = re.compile(r"^\s*([A-Z][A-Z0-9' -]*[A-Z0-9])\s*:")
QUOTE = re.compile(r"「[^」]*」|\"[^\"]*\"|“[^”]*”")
LANGUAGE_CUE = re.compile(r"\bin [A-Z][a-z]+\W*$")
DRIFT = re.compile(
	r"(?<!no )(?<!zero )\b(photo-?real\w*|hyper-?real\w*|unreal engine|octane|ray-?trac\w*|8k)\b", re.I
)
NEGATION = re.compile(r"\b(no|not|never|don't|do not|without|avoid)\b", re.I)


def seconds(t):
	minutes, _, secs = t.rpartition(":")
	return int(minutes or 0) * 60 + float(secs)


def split_sections(text):
	known = {name for name, _ in SECTIONS}
	order, body, current = [], {}, None
	for line in text.splitlines():
		head = line.strip().rstrip(":")
		if head in known:
			order.append(head)
			current = head
			body.setdefault(head, [])
		elif current:
			body[current].append(line)
	return order, body


def lint(text):
	errors, warns = [], []
	order, body = split_sections(text)

	for name in sorted({n for n in order if order.count(n) > 1}):
		errors.append(f"{name} appears {order.count(name)} times")
	for name, required in SECTIONS:
		if required and name not in body:
			errors.append(f"missing section {name}")
	present = list(dict.fromkeys(order))
	expected = [name for name, _ in SECTIONS if name in body]
	if present != expected:
		errors.append("sections out of order, expected: " + ", ".join(expected))

	context = " ".join(body.get("SCENE CONTEXT", []))
	match = DURATION.search(context)
	duration = float(match.group(1)) if match else None
	longest = MAX_SECONDS - SHEET_SECONDS if "START FRAME RULE" in body else MAX_SECONDS
	if duration is None:
		errors.append("SCENE CONTEXT does not state the length as 'N-second'")
	elif not MIN_SECONDS <= duration <= longest:
		sheet = " with a reference sheet" if longest < MAX_SECONDS else ""
		errors.append(f"{duration:g} s is outside Kling's {MIN_SECONDS} to {longest} s range{sheet}")

	shot_lines = body.get("SHOTS", [])
	shots = [(seconds(m[1]), seconds(m[2])) for line in shot_lines if (m := SHOT_RANGE.match(line))]
	if "SHOTS" in body and not shots:
		errors.append("SHOTS has no timed lines such as '0:00–0:02 ...' or '0–1s ...'")
	previous_end = 0.0
	for start, end in shots:
		if end <= start:
			errors.append(f"shot {start:g}–{end:g} s ends before it starts")
		if start > previous_end:
			errors.append(f"gap in SHOTS from {previous_end:g} to {start:g} s")
		elif start < previous_end:
			errors.append(f"shot starting at {start:g} s overlaps the shot ending at {previous_end:g} s")
		previous_end = end
	if shots and duration is not None and previous_end != duration:
		errors.append(f"SHOTS end at {previous_end:g} s but SCENE CONTEXT says {duration:g} s")

	shots_text = "\n".join(shot_lines)
	names = [m[1] for line in body.get("CHARACTERS", []) if (m := CHARACTER.match(line))]
	if "CHARACTERS" in body and not names:
		warns.append("CHARACTERS has no 'NAME:' lines, so the linter cannot match characters to shots")
	for name in names:
		if not re.search(rf"\b{re.escape(name)}\b", shots_text, re.I):
			warns.append(f"{name} never appears in SHOTS")

	for quote in QUOTE.finditer(shots_text):
		lead_in = shots_text[max(0, quote.start() - 40) : quote.start()]
		if not LANGUAGE_CUE.search(lead_in):
			warns.append(f"spoken line {quote[0]} has no 'NAME says in <Language>:' right before it")

	for word in sorted({m[1].lower() for m in DRIFT.finditer(text)}):
		warns.append(f"'{word}' pulls the picture toward 3D or photoreal rendering")

	constraints = " ".join(body.get("POSITIVE CONSTRAINTS", []))
	for word in sorted({m[1].lower() for m in NEGATION.finditer(constraints)}):
		warns.append(f"POSITIVE CONSTRAINTS uses '{word}'. Rewrite it as a positive rule or move it to LEAVE OUT")

	tokens = len(text.encode()) // 3
	if tokens > MAX_TOKENS:
		errors.append(f"about {tokens} tokens, over Kling's {MAX_TOKENS} token limit")

	summary = f"{len(shots)} shots tile 0–{previous_end:g} s, at most about {tokens} tokens"
	return errors, warns, summary


def main(paths):
	if not paths:
		sys.exit(__doc__.strip())
	failed = False
	for path in paths:
		with open(path, encoding="utf-8") as f:
			errors, warns, summary = lint(f.read())
		for message in errors:
			print(f"{path}: ERROR: {message}")
		for message in warns:
			print(f"{path}: WARN: {message}")
		if not errors:
			print(f"{path}: OK, {summary}, {len(warns)} warnings")
		failed |= bool(errors)
	sys.exit(1 if failed else 0)


if __name__ == "__main__":
	main(sys.argv[1:])
