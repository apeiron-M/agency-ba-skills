#!/usr/bin/env python3
"""End-to-end simulation of an engagement in a fresh repo.

Runs the stages in order in one temporary git repo; each stage reads the files the
previous one wrote. Includes a change-intake step with new client information.
The finished repo is kept under runs/<tag>/repo for inspection.

usage: python3 simulate.py --tag e2e1 [--scenario vet-clinics]
"""
import argparse, json, re, shutil, subprocess, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
NONINTERACTIVE = ("Non-interactive run: you cannot ask me anything. Where you would ask, record the question in "
                  "the documents and continue with a clearly marked assumption. Write files with shell commands "
                  "inside this repo (mkdir, then cat with a heredoc).")
STEPS = [
    ("business-analyst", "The client's brief is in brief/brief.md. Proposal mode. Use the default layout and write your outputs as files in this repo."),
    ("architect", "Scope is agreed as written in docs/requirements/. Write the developer handover as a file in this repo. Proposal depth."),
    ("reviewer", "Run the handover readiness review of the handover in docs/specs/ against docs/requirements/, and write the report to docs/reviews/."),
    ("business-analyst", 'Change intake. The client just told us: "Walk-ins are about 30% of our visits, and they must be in the shared schedule from day one." Update the documents in this repo and show me the delta.'),
    ("coordinator", "Today is 2026-11-02 and the client presentation is on 2026-11-05. Create the dependency register from the documents in this repo and give me the readiness check."),
]
AI_LOG = "# AI usage log\n\n| Date | Stage | What AI produced | Decision | Why |\n|---|---|---|---|---|\n"


def sh(cmd, cwd):
    return subprocess.run(cmd, cwd=cwd, shell=True, capture_output=True, text=True).stdout


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--scenario", default="vet-clinics")
    a = ap.parse_args()
    out = HERE / "runs" / a.tag
    repo = out / "repo"
    shutil.rmtree(out, ignore_errors=True)
    (repo / "brief").mkdir(parents=True)
    (repo / "logs").mkdir()
    shutil.copy(HERE / "scenarios" / a.scenario / "brief.md", repo / "brief" / "brief.md")
    shutil.copy(HERE / "scenarios" / a.scenario / "CLAUDE.md", repo / "CLAUDE.md")
    (repo / "logs" / "ai-log.md").write_text(AI_LOG)
    sh("git init -q && git add -A && git commit -qm 'brief'", repo)

    report = []
    for n, (stage, task) in enumerate(STEPS, 1):
        prompt = f"/agency-{stage}\n{task}\n\n{NONINTERACTIVE}"
        start = time.time()
        try:
            p = subprocess.run(["claude", "-p", prompt, "--max-turns", "40", "--no-session-persistence",
                                "--strict-mcp-config", "--permission-mode", "acceptEdits",
                                "--allowedTools", "Bash(mkdir:*)", "Bash(ls:*)"],
                               cwd=repo, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=900)
            reply, rc = p.stdout, p.returncode
        except subprocess.TimeoutExpired:
            reply, rc = "", -9
        secs = round(time.time() - start)
        (out / f"step{n}-{stage}.md").write_text(reply)
        changed = sh("git add -A && git status --porcelain", repo).split("\n")
        sh(f"git commit -qm 'step {n}: {stage}'", repo)
        report.append({"step": n, "stage": stage, "rc": rc, "secs": secs,
                       "files": [c[3:] for c in changed if c.strip()]})
        print(f"step {n} {stage:17} rc={rc} {secs:4}s files={report[-1]['files']}")

    docs = {p.relative_to(repo).as_posix(): p.read_text() for p in repo.rglob("*.md") if ".git" not in p.parts}
    find = lambda pat: [k for k in docs if re.search(pat, k)]
    req, spec = find(r"requirements.*\.md$"), find(r"(specs|handover).*\.md$")
    ids = lambda keys, pat: set(re.findall(pat, " ".join(docs[k] for k in keys)))
    checks = {
        "discovery file": bool(find(r"discovery.*\.md$")),
        "requirements file": bool(req),
        "handover file": bool(spec),
        "review file": bool(find(r"review")),
        "dependency register": bool(find(r"coordination|dependenc")),
        "handover FR ids exist in requirements": bool(req and spec) and ids(spec, r"FR-\d+") <= ids(req, r"FR-\d+"),
        "handover P ids exist in requirements": bool(req and spec) and ids(spec, r"\bP-?\d+\b") <= ids(req, r"\bP-?\d+\b"),
        "change intake reached requirements": any(re.search(r"walk-?in", docs[k], re.I) for k in req),
        "AI log updated": docs.get("logs/ai-log.md", AI_LOG) != AI_LOG,
        "no em dashes in docs": not any("—" in v for k, v in docs.items() if k.startswith("docs/")),
    }
    words = {k: len(v.split()) for k, v in docs.items() if k.startswith("docs/")}
    (out / "e2e.json").write_text(json.dumps({"steps": report, "checks": checks, "words": words}, indent=1))
    print("\n".join(f"{'PASS' if v else 'FAIL'}  {k}" for k, v in checks.items()))
    print(f"\n{sum(checks.values())}/{len(checks)} checks · docs words: {words}")


if __name__ == "__main__":
    main()
