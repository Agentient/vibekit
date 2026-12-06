#!/usr/bin/env python3
"""Mechanical structure checks for one Claude skill directory.

Usage:
    python3 check_structure.py <skill-dir>

Prints a JSON report to stdout: token economics plus one entry per check with
rule ID, status (PASS, FAIL, or WARN), and evidence. WARN means a heuristic hit
that needs human or model judgment before it counts as a FAIL.

Exit codes:
    0  checks ran (the report may still contain FAILs)
    2  input unusable (directory or SKILL.md missing); message on stderr

Standard library only. Python 3.8+.
"""

import json
import os
import re
import sys

# --- Constants (each one traces to a rule in references/assessment-criteria.md) ---

# Rough English estimate used throughout the criteria. Real tokenizers vary by
# about 25 percent either way, so treat token figures as estimates.
CHARS_PER_TOKEN = 4

# Anthropic frontmatter limits (R1.14, R1.4).
NAME_MAX_CHARS = 64
DESCRIPTION_MAX_CHARS = 1024
# Below this the description cannot carry both WHAT and WHEN (R1.4).
DESCRIPTION_MIN_CHARS = 20
RESERVED_NAME_WORDS = ("anthropic", "claude")

# Anthropic guidance for the SKILL.md body (R3.1, R3.12).
BODY_MAX_LINES = 500
BODY_MAX_TOKENS = 5000

# Whole-bundle ceiling (R3.5).
BUNDLE_MAX_TOKENS = 80000

# Reference files longer than this need a table of contents (R3.6).
TOC_THRESHOLD_LINES = 100
# A TOC must appear near the top so a partial read still shows the file's scope.
TOC_SEARCH_LINES = 40

TEXT_EXTENSIONS = {".md", ".txt", ".py", ".sh", ".js", ".ts", ".json", ".yaml",
                   ".yml", ".html", ".css", ".xml", ".csv", ".toml"}
BUNDLE_DIRS = ("references", "reference", "scripts", "assets", "agents", "evals")
IGNORED_FILES = {"LICENSE", "LICENSE.txt", "LICENSE.md", ".DS_Store"}

PATH_RE = re.compile(r"(?<![\w/.-])((?:%s)/[\w./-]*[\w-]\.[A-Za-z0-9]+)" % "|".join(BUNDLE_DIRS))
MD_LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
XML_TAG_RE = re.compile(r"<\s*/?\s*[A-Za-z][\w:-]*[^<>]*>")
PRONOUN_RE = re.compile(r"\b(I|I'm|I'll)\b|\b(me|my|we|our|you|your)\b", re.IGNORECASE)
QUOTED_RE = re.compile(r"\"[^\"]*\"|“[^”]*”|(?<!\w)'[^']+'(?!\w)")
BACKSLASH_PATH_RE = re.compile(r"[A-Za-z0-9_.-]+\\[A-Za-z0-9][A-Za-z0-9_.-]*")
TIME_SENSITIVE_RE = re.compile(
    r"\b(before|after|until|as of|since|starting|prior to)\s+"
    r"((Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)[a-z]*\.?\s+)?(19|20)\d{2}\b",
    re.IGNORECASE)
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
TOC_HEADING_RE =re.compile(r"^#{1,4}\s*(contents|table of contents|toc|index)\b", re.IGNORECASE)


def fail_input(message):
    sys.stderr.write("check_structure: %s\n" % message)
    sys.exit(2)


def read_text(path):
    """Return file text, or None when the file is binary or unreadable."""
    try:
        with open(path, "r", encoding="utf-8") as handle:
            return handle.read()
    except UnicodeDecodeError:
        return None
    except OSError as err:
        return "__READ_ERROR__: %s" % err


def parse_frontmatter(text):
    """Minimal YAML frontmatter parser for name/description, including > and | blocks."""
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return None, 0
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        return None, 0
    fields = {}
    i = 1
    while i < end:
        match = re.match(r"^([A-Za-z_][\w-]*)\s*:\s*(.*)$", lines[i])
        if not match:
            i += 1
            continue
        key, value = match.group(1), match.group(2).strip()
        if value in (">", "|", ">-", "|-", ">+", "|+", ""):
            block = []
            i += 1
            while i < end and (lines[i].startswith((" ", "\t")) or not lines[i].strip()):
                block.append(lines[i].strip())
                i += 1
            joiner = "\n" if value.startswith("|") else " "
            fields[key] = joiner.join(part for part in block if part).strip()
            continue
        i += 1
        while i < end and lines[i].startswith((" ", "\t")) and lines[i].strip():
            value += " " + lines[i].strip()
            i += 1
        fields[key] = value.strip().strip("\"'")
    return fields, end + 1


def strip_fenced(text, inline_as_code=True):
    """Split markdown into (outside_code, inside_code) strings."""
    outside, inside, in_fence = [], [], False
    for line in text.split("\n"):
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            inside.append(line)
            continue
        if not inline_as_code:
            outside.append(line)
            continue
        # Inline code spans count as code: docs often quote a bad path to describe it.
        inside.extend(INLINE_CODE_RE.findall(line))
        outside.append(INLINE_CODE_RE.sub(" ", line))
    return "\n".join(outside), "\n".join(inside)


def has_toc(text):
    head = text.split("\n")[:TOC_SEARCH_LINES]
    if any(TOC_HEADING_RE.match(line.strip()) for line in head):
        return True
    anchor_links = sum(1 for line in head if "](#" in line)
    return anchor_links >= 3


def add(checks, rule, status, evidence):
    checks.append({"rule": rule, "status": status, "evidence": evidence})


def main():
    if len(sys.argv) != 2:
        fail_input("expected exactly one argument, the skill directory. "
                   "Usage: python3 check_structure.py <skill-dir>")
    skill_dir = os.path.abspath(sys.argv[1])
    if not os.path.isdir(skill_dir):
        fail_input("'%s' is not a directory. Pass the folder that contains SKILL.md." % skill_dir)
    skill_md = os.path.join(skill_dir, "SKILL.md")
    if not os.path.isfile(skill_md):
        found = sorted(os.listdir(skill_dir))[:20]
        fail_input("no SKILL.md in '%s'. Files found: %s" % (skill_dir, ", ".join(found) or "none"))

    checks = []
    text = read_text(skill_md)
    if text is None or text.startswith("__READ_ERROR__"):
        fail_input("SKILL.md could not be read as UTF-8 text: %s" % (text or "binary content"))

    # --- Inventory and token economics ---
    files, bundle_tokens, unreadable = [], 0, []
    for root, dirs, names in os.walk(skill_dir):
        dirs[:] = [d for d in dirs if not d.startswith(".") and d != "__pycache__"]
        for name in names:
            if name in IGNORED_FILES or name.startswith("."):
                continue
            full = os.path.join(root, name)
            rel = os.path.relpath(full, skill_dir).replace(os.sep, "/")
            ext = os.path.splitext(name)[1].lower()
            content = read_text(full) if ext in TEXT_EXTENSIONS else None
            if content is None or content.startswith("__READ_ERROR__"):
                if ext in TEXT_EXTENSIONS:
                    unreadable.append(rel)
                files.append({"path": rel, "lines": None, "tokens": None, "text": None})
                continue
            tokens = len(content) // CHARS_PER_TOKEN
            bundle_tokens += tokens
            files.append({"path": rel, "lines": len(content.splitlines()),
                          "tokens": tokens, "text": content})

    # --- D1 metadata ---
    fields, body_start = parse_frontmatter(text)
    dir_name = os.path.basename(skill_dir.rstrip("/"))
    if not fields or not fields.get("name") or not fields.get("description"):
        add(checks, "R1.1", "FAIL", "SKILL.md must open with a --- block holding a non-empty name: and "
            "description:. Found keys: %s" % (sorted(fields) if fields else "no frontmatter"))
        fields = fields or {}
    else:
        add(checks, "R1.1", "PASS", "Frontmatter has name and description.")

    name = fields.get("name", "")
    desc = fields.get("description", "")
    if not name:
        for rule in ("R1.2", "R1.3", "R1.14", "R1.15"):
            add(checks, rule, "FAIL", "name is missing or empty, so this rule cannot pass.")
    else:
        kebab = re.match(r"^[a-z0-9]+(-[a-z0-9]+)*$", name) is not None
        add(checks, "R1.2", "PASS" if kebab else "FAIL",
            "name '%s' %s lowercase letters, digits, and single hyphens." %
            (name, "uses only" if kebab else "must use only"))
        add(checks, "R1.3", "PASS" if name == dir_name else "FAIL",
            "name '%s' vs directory '%s'." % (name, dir_name))
        add(checks, "R1.14", "PASS" if len(name) <= NAME_MAX_CHARS else "FAIL",
            "name is %d chars (max %d)." % (len(name), NAME_MAX_CHARS))
        reserved = [w for w in RESERVED_NAME_WORDS if w in name.lower()]
        xml = bool(XML_TAG_RE.search(name)) or "<" in name or ">" in name
        add(checks, "R1.15", "FAIL" if reserved or xml else "PASS",
            "Reserved words found: %s. XML characters: %s." % (reserved or "none", "yes" if xml else "no"))

    if "description" in fields:
        problems = []
        if len(desc) <= DESCRIPTION_MIN_CHARS:
            problems.append("only %d chars" % len(desc))
        if len(desc) > DESCRIPTION_MAX_CHARS:
            problems.append("%d chars exceeds %d" % (len(desc), DESCRIPTION_MAX_CHARS))
        if XML_TAG_RE.search(desc):
            problems.append("contains XML tag '%s'" % XML_TAG_RE.search(desc).group(0))
        add(checks, "R1.4", "FAIL" if problems else "PASS",
            "; ".join(problems) if problems else
            "description is %d chars, %d words, no XML tags." % (len(desc), len(desc.split())))
        unquoted = QUOTED_RE.sub(" ", desc)
        hits = sorted(set(m.group(0) for m in PRONOUN_RE.finditer(unquoted)))
        add(checks, "R1.5 / A4", "WARN" if hits else "PASS",
            ("Pronouns outside quoted user phrases: %s. Confirm whether the description "
             "speaks in first or second person." % hits) if hits else
            "No first- or second-person pronouns outside quoted phrases.")

    # --- D3 context window ---
    body = "\n".join(text.split("\n")[body_start:])
    body_lines = len(body.splitlines())
    body_tokens = len(body) // CHARS_PER_TOKEN
    add(checks, "R3.1", "PASS" if body_lines <= BODY_MAX_LINES else "FAIL",
        "SKILL.md body is %d lines (max %d)." % (body_lines, BODY_MAX_LINES))
    add(checks, "R3.12", "PASS" if body_tokens <= BODY_MAX_TOKENS else "FAIL",
        "SKILL.md body is ~%d tokens (max %d)." % (body_tokens, BODY_MAX_TOKENS))
    add(checks, "R3.5", "PASS" if bundle_tokens <= BUNDLE_MAX_TOKENS else "FAIL",
        "Bundle is ~%d tokens across %d files (max %d)." % (bundle_tokens, len(files), BUNDLE_MAX_TOKENS))

    md_refs = [f for f in files if f["path"] != "SKILL.md" and f["path"].endswith(".md") and f["text"]]
    for ref in md_refs:
        if ref["lines"] > TOC_THRESHOLD_LINES:
            ok = has_toc(ref["text"])
            add(checks, "R3.6", "PASS" if ok else "FAIL",
                "%s is %d lines; table of contents %s in first %d lines." %
                (ref["path"], ref["lines"], "found" if ok else "missing", TOC_SEARCH_LINES))

    all_paths = {f["path"] for f in files}
    md_paths = {f["path"] for f in md_refs}
    nested = []
    for ref in md_refs:
        outside, _ = strip_fenced(ref["text"], inline_as_code=False)
        for other in md_paths - {ref["path"]}:
            if other in outside or ("`%s`" % os.path.basename(other)) in outside:
                nested.append("%s -> %s" % (ref["path"], other))
    add(checks, "R3.11", "FAIL" if nested else "PASS",
        ("Reference files point to other reference files (keep one level deep from "
         "SKILL.md): %s" % nested) if nested else "No reference-to-reference links.")

    # --- D4 resources ---
    mentioned = set(m.group(1).rstrip(".") for m in PATH_RE.finditer(text))
    for label, target in MD_LINK_RE.findall(text):
        if not re.match(r"^(https?:|mailto:|#)", target):
            mentioned.add(target.split("#")[0])
    mentioned = {m for m in mentioned if m and "[" not in m and "<" not in m}
    missing = sorted(m for m in mentioned if not os.path.exists(os.path.join(skill_dir, m)))
    add(checks, "R4.2 / A1", "FAIL" if missing else "PASS",
        ("Referenced in SKILL.md but not found: %s. Present files: %s" %
         (missing, sorted(all_paths))) if missing else
        "All %d referenced paths exist." % len(mentioned))

    mismatches = []
    for label, target in MD_LINK_RE.findall(text):
        if "/" in label and label.strip("`") != target and not target.startswith("http"):
            mismatches.append("[%s](%s)" % (label, target))
    add(checks, "A5", "FAIL" if mismatches else "PASS",
        ("Link text names a different path than its target: %s" % mismatches)
        if mismatches else "No link text and target mismatches.")

    orphans = []
    for f in files:
        if f["path"] == "SKILL.md" or f["path"].startswith("evals/"):
            continue
        if f["path"] not in text and ("`%s`" % os.path.basename(f["path"])) not in text:
            orphans.append(f["path"])
    add(checks, "R4.4", "FAIL" if orphans else "PASS",
        ("Files never mentioned in SKILL.md: %s" % orphans) if orphans else
        "Every bundled file is mentioned in SKILL.md.")

    has_scripts = any(f["path"].startswith("scripts/") for f in files)

    # --- Anti-patterns scanned across all markdown ---
    bs_out, bs_code, time_hits = [], [], []
    for f in [x for x in files if x["path"].endswith(".md") and x["text"]]:
        outside, inside = strip_fenced(f["text"])
        bs_out += ["%s: %s" % (f["path"], h) for h in BACKSLASH_PATH_RE.findall(outside)]
        bs_code += ["%s: %s" % (f["path"], h) for h in BACKSLASH_PATH_RE.findall(inside)]
        time_hits += ["%s: '%s'" % (f["path"], m.group(0)) for m in TIME_SENSITIVE_RE.finditer(outside)]
    if bs_out:
        add(checks, "A14", "FAIL", "Backslash paths in prose: %s" % bs_out[:10])
    elif bs_code:
        add(checks, "A14", "WARN", "Backslash paths only inside code blocks (may be a test "
            "fixture or a Windows command): %s" % bs_code[:10])
    else:
        add(checks, "A14", "PASS", "No backslash paths.")
    add(checks, "A15", "WARN" if time_hits else "PASS",
        ("Possible time-sensitive phrasing: %s. Move to an 'Old patterns' section or "
         "remove." % time_hits[:10]) if time_hits else "No date-conditional phrasing found.")

    if unreadable:
        add(checks, "INFO", "WARN", "Text files that could not be read as UTF-8: %s" % unreadable)

    report = {
        "skill": name or dir_name,
        "path": skill_dir,
        "has_scripts": has_scripts,
        "token_economics": {
            "skill_md_body_lines": body_lines,
            "skill_md_body_tokens": body_tokens,
            "bundle_tokens": bundle_tokens,
            "files": [{"path": f["path"], "lines": f["lines"], "tokens": f["tokens"]} for f in files],
        },
        "checks": checks,
        "summary": {
            "fail": sum(1 for c in checks if c["status"] == "FAIL"),
            "warn": sum(1 for c in checks if c["status"] == "WARN"),
            "pass": sum(1 for c in checks if c["status"] == "PASS"),
        },
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
