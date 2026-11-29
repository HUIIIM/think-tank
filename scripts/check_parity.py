#!/usr/bin/env python3
"""Bilingual parity check (issue #35): the two editions of each document ship together.

- SKILL.zh.md is the full Chinese edition. SKILL.md is already written in Chinese, so
  everything after the marker line in SKILL.zh.md must equal SKILL.md after its YAML
  frontmatter, byte for byte. A change to one file without the other fails.
- README.zh.md is the full Chinese translation of README.md. Its structure must match:
  the same sequence of heading levels, the same number of table rows, fenced code blocks,
  list items and paragraphs (blocks separated by blank lines), the same number of cells in
  each table row, and the same inline code spans and link targets (as multisets; in-page "#"
  anchors and the README.md <-> README.zh.md cross-links are ignored), so a section,
  paragraph, row, cell, bullet, path or link added to or dropped from one edition fails.

- SKILL.en.md is the English full-text edition (issue #54; SKILL.md prevails if they
  disagree). Everything after its marker line must have the same structure as the SKILL.md
  body, by the same measures as the README pair; inline code spans are kept verbatim
  (including Chinese command words), so they must match exactly as well.

Limits: a changed or dropped sentence inside a paragraph is not detected, nor are bare URLs
or emphasis such as **bold**, so the README and SKILL.en.md translations are kept in step by hand. Cells are
counted by "|" characters, so a "|" inside inline code in a table row counts too. Headings are ATX headings at column 0 ("#" to "######"); indented and setext
headings are not counted. Any line whose first non-space character is "|" counts as a
table row. Line endings are normalised by text-mode reading, so CRLF and LF compare equal.

Usage: python3 scripts/check_parity.py [repo-root]. Exit status 1 on any mismatch.
"""

import re
import sys
from pathlib import Path

MARKER = "<!-- 正文开始：以下与 SKILL.md 正文（frontmatter 之后）逐字相同，由 scripts/check_parity.py 校验 -->"
EN_MARKER = "<!-- Body starts: structure mirrors the SKILL.md body (after its frontmatter); checked by scripts/check_parity.py -->"
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")


def skill_body(text: str) -> str | None:
    """SKILL.md text after the closing '---' of its frontmatter, or None if there is none."""
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return "\n".join(lines[i + 1:])
    return None


CROSS = {"README.md", "README.zh.md"}


def structure(text: str) -> tuple[list[int], int, int, int, int, list[int], list[str], list[str]]:
    """Heading levels in order, table rows, fenced code blocks, list items, paragraphs, cells
    per table row, inline code spans and link targets, all outside fenced code."""
    levels: list[int] = []
    rows = 0
    blocks = 0
    items = 0
    code: list[str] = []
    links: list[str] = []
    paragraphs = 0
    cells: list[int] = []
    blank = True
    fence = ""
    for line in text.split("\n"):
        m = FENCE.match(line)
        if not fence:
            if line.strip() and blank:
                paragraphs += 1
            blank = not line.strip()
        if fence:
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence) and not line[m.end():].strip():
                fence = ""
            continue
        if m:
            fence = m.group(1)
            blocks += 1
            continue
        code += re.findall(r"`([^`]+)`", line)
        links += [t for t in re.findall(r"\]\(([^)\s]+)\)", line) if not t.startswith("#") and t not in CROSS]
        h = re.match(r"^(#{1,6}) +\S", line)
        if h:
            levels.append(len(h.group(1)))
        elif line.lstrip().startswith("|"):
            rows += 1
            cells.append(line.count("|"))
        elif re.match(r"^\s*(?:[-*+]|\d+[.)]) +\S", line):
            items += 1
    return levels, rows, blocks, items, paragraphs, cells, sorted(code), sorted(links)


def compare(base_name: str, base: str, other_name: str, other: str) -> list[str]:
    """Structural differences between two editions of one document."""
    problems: list[str] = []
    a, b = structure(base), structure(other)
    names = ("标题层级序列", "表格行数", "代码块数", "列表项数", "段落数", "各表格行的单元格数")
    for name, x, y in zip(names, a[:6], b[:6]):
        if x != y:
            problems.append(f"{other_name} 与 {base_name} 的{name}不一致：{y} ≠ {x}")
    for name, x, y in (("行内代码", a[6], b[6]), ("链接目标", a[7], b[7])):
        only_base = sorted(set(x) - set(y)) + [v for v in set(x) & set(y) if x.count(v) > y.count(v)]
        only_other = sorted(set(y) - set(x)) + [v for v in set(x) & set(y) if y.count(v) > x.count(v)]
        if only_base or only_other:
            problems.append(f"{other_name} 与 {base_name} 的{name}不一致：仅 {base_name} 有或更多 {only_base}，仅 {other_name} 有或更多 {only_other}")
    return problems


def check(root: Path) -> list[str]:
    problems: list[str] = []
    try:
        skill = (root / "SKILL.md").read_text(encoding="utf-8")
        skill_zh = (root / "SKILL.zh.md").read_text(encoding="utf-8")
        skill_en = (root / "SKILL.en.md").read_text(encoding="utf-8")
        readme = (root / "README.md").read_text(encoding="utf-8")
        readme_zh = (root / "README.zh.md").read_text(encoding="utf-8")
    except OSError as e:
        return [f"无法读取：{e}"]
    body = skill_body(skill)
    if body is None:
        problems.append("SKILL.md 没有 YAML frontmatter")
    elif skill_zh.count(MARKER) != 1:
        problems.append("SKILL.zh.md 须恰有一行正文开始标记")
    else:
        zh_body = skill_zh.split(MARKER, 1)[1]
        zh_body = zh_body.removeprefix("\n")
        if zh_body != body:
            a, b = body.split("\n"), zh_body.split("\n")
            n = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
            problems.append(f"SKILL.zh.md 正文与 SKILL.md 不一致（正文第 {n + 1} 行起）")
    problems += compare("README.md", readme, "README.zh.md", readme_zh)
    if body is not None:
        if skill_en.count(EN_MARKER) != 1:
            problems.append("SKILL.en.md 须恰有一行正文开始标记")
        else:
            problems += compare("SKILL.md 正文", body, "SKILL.en.md", skill_en.split(EN_MARKER, 1)[1])
    return problems


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    problems = check(root)
    for p in problems:
        print(f"ERROR {p}")
    print("双语对等：通过" if not problems else f"双语对等：{len(problems)} 处不一致")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
