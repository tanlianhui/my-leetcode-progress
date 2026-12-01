"""Build problem notes and the README index from a LeetCode export.

Usage:
    python tools/build_from_export.py data/leetcode-export.json

The export is a JSON list with one object per solved problem (see
tools/export_snippet.js for how it is produced in the browser).

- New problems get a fresh file in problems/ with the accepted code and stats.
- Existing problem files keep everything you wrote; only the block between
  <!-- stats:start --> and <!-- stats:end --> is inserted or replaced.
- The README table between <!-- index:start --> and <!-- index:end --> is
  rebuilt from every file in problems/.
"""

import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROBLEMS = ROOT / "problems"
README = ROOT / "README.md"

FENCE = {
    "python3": "python", "python": "python", "cpp": "cpp", "java": "java",
    "javascript": "javascript", "typescript": "typescript", "c": "c",
    "csharp": "csharp", "golang": "go", "rust": "rust", "kotlin": "kotlin",
    "swift": "swift", "ruby": "ruby", "scala": "scala", "php": "php",
    "mysql": "sql", "mssql": "sql", "oraclesql": "sql", "postgresql": "sql",
    "pythondata": "python", "bash": "bash",
}

STATS_START, STATS_END = "<!-- stats:start -->", "<!-- stats:end -->"
INDEX_START, INDEX_END = "<!-- index:start -->", "<!-- index:end -->"


def pct(x):
    return f"{x:.1f}%" if isinstance(x, (int, float)) else "—"


def date(ts):
    try:
        return datetime.fromtimestamp(int(ts), tz=timezone.utc).strftime("%Y-%m-%d")
    except (TypeError, ValueError):
        return "—"


def stats_block(p):
    return "\n".join([
        STATS_START,
        "## LeetCode stats (latest accepted submission)",
        "| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |",
        "|---|---|---|---|---|---|---|",
        f"| {p['langName']} | {p['runtime'] or '—'} | {pct(p['runtimePercentile'])} "
        f"| {p['memory'] or '—'} | {pct(p['memoryPercentile'])} "
        f"| {date(p['timestamp'])} | {p['numSubmitted']} |",
        STATS_END,
    ])


def new_file(p):
    title = p["difficulty"].title()
    topics = ", ".join(p["topics"]) or "—"
    fence = FENCE.get(p["lang"], "")
    return f"""# {p['id']}. {p['title']}

**Difficulty:** {title} · **Topics:** {topics} · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/{p['slug']}/

{stats_block(p)}

## Summary
_To add, in my own words._

## Accepted solution
```{fence}
{p['code'].rstrip()}
```

## Complexity
_To add._

## Notes
_To add._
"""


def upsert_stats(text, p):
    block = stats_block(p)
    if STATS_START in text:
        return re.sub(re.escape(STATS_START) + r".*?" + re.escape(STATS_END),
                      lambda _: block, text, flags=re.S)
    # insert after the Link line
    lines = text.split("\n")
    for i, line in enumerate(lines):
        if line.startswith("**Link:**"):
            return "\n".join(lines[:i + 1] + ["", block] + lines[i + 1:])
    return text.rstrip() + "\n\n" + block + "\n"


def parse_file(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"#\s*(\d+)\.\s*(.+)", text)
    head = re.search(r"\*\*Difficulty:\*\*\s*([^·]+)·\s*\*\*Topics:\*\*\s*([^·]+)·\s*\*\*Status:\*\*\s*(.+)", text)
    status = head.group(3) if head else ""
    mark = "✅" if "✅" in status else ""
    if "🟡" in status:
        mark = (mark + " 🟡").strip()
    return {
        "id": int(m.group(1)) if m else 0,
        "title": m.group(2).strip() if m else path.stem,
        "difficulty": head.group(1).strip() if head else "—",
        "topics": head.group(2).strip() if head else "—",
        "status": mark or "—",
        "file": f"problems/{path.name}",
    }


def build_index(export_by_id):
    rows = sorted((parse_file(f) for f in PROBLEMS.glob("*.md")), key=lambda r: r["id"])
    out = [INDEX_START,
           "| # | Title | Difficulty | Topics | Runtime beats | Memory beats | Status |",
           "|---|---|---|---|---|---|---|"]
    for r in rows:
        p = export_by_id.get(r["id"])
        topics = ", ".join(t.strip() for t in r["topics"].split(",")[:3])
        out.append(f"| {r['id']} | [{r['title']}]({r['file']}) | {r['difficulty']} | {topics} "
                   f"| {pct(p['runtimePercentile']) if p else '—'} "
                   f"| {pct(p['memoryPercentile']) if p else '—'} | {r['status']} |")
    out.append(INDEX_END)
    return "\n".join(out), len(rows)


def main(export_path):
    data = json.loads(Path(export_path).read_text(encoding="utf-8"))
    PROBLEMS.mkdir(exist_ok=True)
    created = updated = 0
    by_id = {}
    for p in data:
        if not p.get("code"):
            continue
        p["id"] = int(p["id"])
        by_id[p["id"]] = p
        path = PROBLEMS / f"{p['id']:04d}-{p['slug']}.md"
        if path.exists():
            path.write_text(upsert_stats(path.read_text(encoding="utf-8"), p), encoding="utf-8", newline="\n")
            updated += 1
        else:
            path.write_text(new_file(p), encoding="utf-8", newline="\n")
            created += 1

    table, n = build_index(by_id)
    readme = README.read_text(encoding="utf-8")
    if INDEX_START in readme:
        readme = re.sub(re.escape(INDEX_START) + r".*?" + re.escape(INDEX_END), lambda _: table, readme, flags=re.S)
    else:
        readme = re.sub(r"(## Problems\n\n)(?:\|.*\n)+", lambda m: m.group(1) + table + "\n", readme, count=1)
    README.write_text(readme, encoding="utf-8", newline="\n")
    print(f"created {created}, updated {updated}, index rows {n}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ROOT / "data" / "leetcode-export.json")
