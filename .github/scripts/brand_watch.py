#!/usr/bin/env python3
"""Conservative, public-signal brand watch. A match is a review lead, not a legal finding."""
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote_plus
from urllib.request import Request, urlopen
from urllib.error import HTTPError
import argparse
import json
import os
import sys
import time

API = "https://api.github.com"
ALLOWED = {"yayan-web/offstage-releases", "yayan-web/offstage"}
OFFICIAL_MARKERS = ["offstage.xin", "9nphg4scr9md", "offstage-v0.7.6.exe", "yayan-web/offstage-releases"]
RISK_TERMS = ["free download", "crack", "repack", "activator", "免费下载", "破解", "激活工具", "官方下载", "绿色版"]
# These are redistribution or tampering terms. Generic marketing phrases such as
# "free download" stay report-only even when an official identifier is present.
AUTO_ISSUE_RISK_TERMS = ["crack", "repack", "activator", "keygen", "破解", "激活工具", "绿色版"]
REPO_QUERIES = [
    'offstage in:name,description,readme',
    '"offstage.xin" in:readme,description',
    '"9NPHG4SCR9MD" in:readme,description',
    '"OffStage-v0.7.6.exe" in:readme,description',
]
CODE_QUERIES = ['"offstage.xin"', '"9NPHG4SCR9MD"', '"OffStage-v0.7.6.exe"']

class GitHub:
    def __init__(self, token):
        self.token = token

    def request(self, method, path_or_url, payload=None):
        url = path_or_url if path_or_url.startswith("https://") else API + path_or_url
        headers = {"Accept": "application/vnd.github+json", "User-Agent": "OffStage-official-brand-watch",
                   "X-GitHub-Api-Version": "2022-11-28"}
        if self.token:
            headers["Authorization"] = "Bearer " + self.token
        data = None if payload is None else json.dumps(payload).encode("utf-8")
        if data is not None:
            headers["Content-Type"] = "application/json"
        req = Request(url, data=data, headers=headers, method=method)
        for attempt in range(4):
            try:
                with urlopen(req, timeout=45) as response:
                    raw = response.read()
                    return json.loads(raw.decode("utf-8")) if raw else None
            except HTTPError as exc:
                detail = exc.read().decode("utf-8", "replace")[:800]
                if exc.code in (403, 429) and attempt < 3 and ("rate" in detail.lower() or exc.code == 429):
                    retry_after = exc.headers.get("Retry-After")
                    try:
                        delay = float(retry_after)
                    except (TypeError, ValueError):
                        delay = float(8 * (attempt + 1))
                    time.sleep(min(max(delay + 1, 2), 35))
                    continue
                raise RuntimeError("GitHub %s %s: HTTP %s %s" % (method, url, exc.code, detail)) from None

def search(client, kind, query):
    result = []
    for page in (1, 2):
        url = "/search/%s?q=%s&per_page=50&page=%d" % (kind, quote_plus(query), page)
        items = client.request("GET", url).get("items", [])
        result.extend(items)
        if len(items) < 50:
            break
    return result

def triage(repositories, code_results):
    by_repo = {}
    for item in repositories:
        full = item.get("full_name", "")
        if not full or full.lower() in ALLOWED:
            continue
        text = " ".join(str(item.get(k) or "") for k in ("name", "description")) + " " + " ".join(item.get("topics") or [])
        by_repo[full] = {
            "repository": full, "url": item.get("html_url") or ("https://github.com/" + full),
            "name": item.get("name", full.split("/")[-1]), "description": item.get("description") or "",
            "fork": bool(item.get("fork")), "archived": bool(item.get("archived")),
            "metadata": text, "code_paths": [], "official_markers": sorted({m for m in OFFICIAL_MARKERS if m in text.lower()}),
        }
    for item in code_results:
        repo = item.get("repository") or {}
        full = repo.get("full_name", "")
        if not full or full.lower() in ALLOWED:
            continue
        entry = by_repo.setdefault(full, {
            "repository": full, "url": repo.get("html_url") or ("https://github.com/" + full),
            "name": full.split("/")[-1], "description": repo.get("description") or "",
            "fork": bool(repo.get("fork")), "archived": bool(repo.get("archived")),
            "metadata": (full + " " + (repo.get("description") or "")).lower(), "code_paths": [], "official_markers": [],
        })
        path = item.get("path", "")
        if path and path not in entry["code_paths"]:
            entry["code_paths"].append(path)
        fragments = " ".join((item.get("text_matches") or [])[0:1])
        combined = (entry["metadata"] + " " + path + " " + fragments).lower()
        entry["official_markers"] = sorted({m for m in OFFICIAL_MARKERS if m in combined})
        if fragments:
            entry["code_excerpt"] = fragments[:500]
    findings = []
    for entry in by_repo.values():
        low = (entry["metadata"] + " " + " ".join(entry["code_paths"]) + " " + entry.get("code_excerpt", "")).lower()
        if "offstage" not in low and "9nphg4scr9md" not in low and "offstage.xin" not in low:
            continue
        # Broad mentions without official identifiers are kept as low-noise inventory only.
        brand_mention = "offstage" in (entry["name"] + " " + entry["description"]).lower()
        markers = entry["official_markers"]
        risk = [term for term in RISK_TERMS if term in low]
        # A generic project named "offstage" is not evidence of impersonation.
        # Auto-issue only when exact official identifiers AND explicit
        # redistribution/tampering wording are both present. Everything else is
        # kept in the report for a human to review without opening an issue.
        auto_risk = [term for term in AUTO_ISSUE_RISK_TERMS if term in low]
        if markers and auto_risk:
            confidence, action = "high", "auto-issue-for-human-review"
        elif markers or brand_mention:
            confidence, action = "medium" if markers else "low", "report-only"
        else:
            continue
        entry.update({"confidence": confidence, "action": action, "risk_terms": risk})
        findings.append(entry)
    order = {"high": 0, "medium": 1, "low": 2}
    return sorted(findings, key=lambda x: (order[x["confidence"]], x["repository"].lower()))

def markdown(report, generated):
    lines = ["# OffStage brand watch", "", "Generated: " + generated, "",
             "This is a best-effort public GitHub search, not a legal conclusion, takedown notice, continuous surveillance, or proof of impersonation. Medium/low results are leads for human review.", "",
             "- High-priority leads: **%d**" % report["counts"]["high"],
             "- Medium leads: **%d**" % report["counts"]["medium"],
             "- Low mentions: **%d**" % report["counts"]["low"], "",
             "| Priority | Repository | Why it matched | Suggested action |", "|---|---|---|---|"]
    for f in report["findings"][:100]:
        why = []
        if f["official_markers"]: why.append("official identifier:" + ", ".join(f["official_markers"]))
        if f["risk_terms"]: why.append("terms:" + ", ".join(f["risk_terms"]))
        if not why: why.append("brand-name mention only")
        lines.append("| %s | [%s](%s) | %s | %s |" % (f["confidence"], f["repository"], f["url"], "; ".join(why).replace("|", "/"), f["action"]))
    if not report["findings"]:
        lines.append("| — | No brand-related results in this scan | — | No action |")
    lines += ["", "Auto-created issues ask the maintainer to *review* a lead. They are not accusations and should not be used to harass a repository owner. Broad searches can miss private, renamed or non-GitHub sites.", ""]
    return "\n".join(lines)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--offline-fixture", help="JSON list of repository search items; no network access")
    parser.add_argument("--dry-run", action="store_true", help="Never create or update issues")
    parser.add_argument("--output-dir", default="artifacts/brand-watch")
    args = parser.parse_args()
    token = os.environ.get("GITHUB_TOKEN", "")
    client = GitHub(token)
    errors = []
    if args.offline_fixture:
        repositories = json.loads(Path(args.offline_fixture).read_text(encoding="utf-8"))
        code_results = []
    else:
        if not token:
            raise SystemExit("GITHUB_TOKEN is required for live search")
        repositories, code_results = [], []
        for query in REPO_QUERIES:
            try: repositories.extend(search(client, "repositories", query))
            except Exception as exc: errors.append(str(exc))
        for query in CODE_QUERIES:
            try: code_results.extend(search(client, "code", query))
            except Exception as exc: errors.append(str(exc))
            time.sleep(2)
        if len(errors) == len(REPO_QUERIES) + len(CODE_QUERIES):
            raise SystemExit("All searches failed: " + " | ".join(errors))
    findings = triage(repositories, code_results)
    counts = {key: sum(1 for f in findings if f["confidence"] == key) for key in ("high", "medium", "low")}
    generated = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    report = {"generatedAtUTC": generated, "method": "public GitHub repository and code search", "scopeNote": "Review leads only; not a legal finding.", "queries": {"repositories": REPO_QUERIES, "code": CODE_QUERIES}, "counts": counts, "errors": errors, "findings": findings}
    out = Path(args.output_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    text = markdown(report, generated)
    (out / "report.md").write_text(text + "\n", encoding="utf-8")
    repo = os.environ.get("GITHUB_REPOSITORY", "")
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as handle:
            handle.write(text + "\n")
    if errors:
        print("Search warnings: " + " | ".join(errors), file=sys.stderr)
    if args.offline_fixture or args.dry_run:
        print(json.dumps({"dryRun": True, "counts": counts, "findings": findings}, ensure_ascii=False))
        return
    if repo.lower() != "yayan-web/offstage-releases":
        print("Issue creation skipped: repository is not the official Releases repo")
        return
    # Create the label on demand so the first real alert cannot fail on a missing label.
    try:
        client.request("GET", "/repos/" + repo + "/labels/brand-watch")
    except RuntimeError as exc:
        if "HTTP 404" not in str(exc): raise
        client.request("POST", "/repos/" + repo + "/labels", {"name": "brand-watch", "color": "b91c1c", "description": "Automated brand/impersonation review lead; not a legal finding"})
    existing = client.request("GET", "/repos/" + repo + "/issues?state=open&labels=brand-watch&per_page=100")
    titles = {issue.get("title") for issue in existing}
    for finding in findings:
        if finding["action"] != "auto-issue-for-human-review":
            continue
        title = "[brand-watch] Review possible impersonation: " + finding["repository"]
        if title in titles:
            continue
        body = ("This weekly automated scan found a **review lead**, not a proven impersonation or legal violation.\n\n"
                "- Repository: " + finding["url"] + "\n"
                "- Signals: official identifiers `" + ", ".join(finding["official_markers"]) + "`; risk words: " + (", ".join(finding["risk_terms"]) or "none") + "\n"
                "- Description: " + (finding["description"][:500] or "(none)") + "\n\n"
                "Please check whether it is an authorised mirror or a legitimate discussion. The official repo allowlist is `yayan-web/OffStage-Releases` and `yayan-web/OffStage`. Do not accuse the owner based on automation alone.\n\n"
                "Policy: https://github.com/yayan-web/OffStage-Releases/blob/main/TRADEMARKS.md\n")
        client.request("POST", "/repos/" + repo + "/issues", {"title": title, "body": body, "labels": ["brand-watch"]})
        print("Opened moderation review issue: " + title)

if __name__ == "__main__":
    main()
