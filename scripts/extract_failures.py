import base64
import html
import json
import re
import sys
from pathlib import Path

FALLBACK = "No usable html report, use triage/failed.log.\n"


# pull failed tests and their screenshots out of the pytest-html report
def extract(report_path, out_dir):
    out = Path(out_dir)
    out.mkdir(exist_ok=True)
    report = Path(report_path)

    # any problem reading the report: leave a note, the agent still has the log
    try:
        page = report.read_text(encoding="utf-8")
        blob = re.search(r'data-jsonblob="([^"]*)"', page).group(1)
        tests = json.loads(html.unescape(blob)).get("tests", {})
    except (OSError, AttributeError, ValueError):
        (out / "failures.md").write_text(FALLBACK, encoding="utf-8")
        return 0

    lines = []
    count = 0
    for test_id, runs in tests.items():
        for run in runs:
            if run.get("result", "").lower() not in ("failed", "error"):
                continue
            count += 1
            lines.append(f"## {count}. {test_id} ({run['result']})\n")
            lines.append("```\n" + html.unescape(run.get("log", ""))[-3000:] + "\n```\n")
            # save each screenshot as its own png, skip any that won't decode
            for i, extra in enumerate(run.get("extras", [])):
                if extra.get("format_type") != "image":
                    continue
                try:
                    png = base64.b64decode(extra["content"].split(",", 1)[-1])
                except (KeyError, ValueError):
                    continue
                shot = out / f"failure_{count}_{i}.png"
                shot.write_bytes(png)
                lines.append(f"Screenshot: {shot.name}\n")

    (out / "failures.md").write_text("\n".join(lines) or "No failed tests in the report.\n", encoding="utf-8")
    return count


# usage: python scripts/extract_failures.py report.html triage
if __name__ == "__main__":
    print(f"{extract(sys.argv[1], sys.argv[2])} failed test(s)")
