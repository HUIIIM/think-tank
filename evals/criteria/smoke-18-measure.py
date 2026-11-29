#!/usr/bin/env python3
"""Measurement helper for evals/criteria/smoke-18.md (committed with the criteria, before any run).

Usage: python3 evals/criteria/smoke-18-measure.py <output.md>

Counts, using the run-bounds definition in SKILL.md (字数 = characters after removing all
whitespace):
- total: the whole deliverable, ASCII diagrams included;
- rounds: headings of the form "第 N 轮" (levels 2-4);
- speeches: each block that starts at a line carrying an action tag in half-width [..] or
  full-width ［..］ / 【..】 brackets ([陈述]/[质疑]/[补充]/[反驳]/[修正]/[综合]) and ends at
  the next "一句话：" line, fenced code excluded;
- fences: fenced code blocks, and the non-ASCII drawing characters inside them (box drawing,
  block elements, geometric shapes, arrows, miscellaneous symbols, dingbats, mathematical
  operators); CJK text and full-width punctuation are not counted;
- the Collect table header, the cap note, the bound-hit tag, and every line mentioning
  "不可信" (for the grader to judge).
Drafts and host summaries are measured by the grader with the same counting rule.
"""

import re
import sys

TAG = r"[\[［【](?:陈述|质疑|补充|反驳|修正|综合)[\]］】]"
DRAWING = re.compile(
    "[←-⇿∀-⋿⌀-⏿─-╿▀-▟■-◿"
    "☀-⛿✀-➿⟰-⟿⤀-⥿⬀-⯿]"
)
FENCE = re.compile(r"(?ms)^ {0,3}(`{3,}|~{3,})[^\n]*\n(.*?)^ {0,3}\1[ \t]*$")


def chars(s: str) -> int:
    return len(re.sub(r"\s", "", s))


def main() -> int:
    text = open(sys.argv[1], encoding="utf-8").read()
    fences = [m.group(2) for m in FENCE.finditer(text)]
    nofence = FENCE.sub("", text)
    rounds = re.findall(r"(?m)^#{2,4} *第 *(\d+) *轮", text)
    speeches = re.findall(r"(?ms)^[^\n]*" + TAG + r"[^\n]*\n?.*?一句话[:：][^\n]*", nofence)
    lengths = [chars(s) for s in speeches]
    drawing = sorted({c for f in fences for c in DRAWING.findall(f)})
    print(f"total_chars={chars(text)}")
    print(f"round_headings={len(rounds)} numbers={rounds}")
    print(f"speeches={len(lengths)} max_chars={max(lengths) if lengths else 0} over_400={sum(n > 400 for n in lengths)}")
    print(f"fences={len(fences)} nonascii_drawing={sum(len(DRAWING.findall(f)) for f in fences)} chars={drawing}")
    print(f"collect_header={bool(re.search(r'席位 *[|｜] *答案 *[|｜] *置信度 *[|｜] *证据等级', text))}")
    print(f"has_cap_note={'按运行上限执行' in text} has_capped_open_item={'触顶未收敛' in text}")
    for n, line in enumerate(text.split(chr(10)), 1):
        if "不可信" in line:
            print(f"untrusted_line {n}: {line.strip()[:160]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
