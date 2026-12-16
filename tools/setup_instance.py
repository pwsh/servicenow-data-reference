"""Bring a new ServiceNow DEVELOPER instance to the state of the one this reference was checked on.

Read SETUP.md first. The list of plugins and apps is setup/apps.json. The script compares the instance with the
list and does only what is missing, so run it again whenever something failed.

THIS CHANGES THE INSTANCE when --yes is given: it installs plugins and apps and grants roles to your user.
Without --yes it only checks and writes the report.

Usage:
  python -I tools/setup_instance.py                        # check only: what is there, what is missing
  python -I tools/setup_instance.py --yes                  # install what is missing, grant roles, check rows
  python -I tools/setup_instance.py --yes --only sn_vul,sn_bia
  python -I tools/setup_instance.py --yes --skip com.snc.cmdb.csdm.activation
  python -I tools/setup_instance.py --export new           # then export to sources/instance-new

Credentials come from the same environment variables as tools/export_instance.py: SN_INSTANCE, SN_USER,
SN_PASSWORD. The user needs the admin role.

Each item is installed as its own job, so one failure does not stop the others. A job that is still running when the
script stops is remembered in setup/pending.json and watched again on the next run. The report goes to
setup/report.md; it never contains the instance address or the user. Both files are ignored by git.
Exit code 0: everything is there. 1: something needs attention. 2: stopped early.
The check-only run is verified on a Brazil developer instance (2026-12-16); installing is tested on a simulated one only. Standard library only.
"""
from __future__ import annotations

import argparse
import contextlib
import io
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT / "tools"))
import install_apps as ia  # noqa: E402
from export_instance import flat, make_client  # noqa: E402

LIST = ROOT / "setup" / "apps.json"
REPORT = ROOT / "setup" / "report.md"
PENDING = ROOT / "setup" / "pending.json"
CICD = "com.glide.continuousdelivery"
ORDER = ["failed", "not offered", "not available", "missing", "still running", "not tried",
         "installed, demo data missing", "installed, rows not readable", "installed", "already there", "skipped"]
GOOD = {"installed", "already there", "skipped"}
BY_HAND = "Install it in the web interface (All > System Applications > All Available Applications)."
DEMO_HINT = "Load its demo data in the web interface (see SETUP.md, step 5)."


class Stop(Exception):
    """The run cannot go on, for example because a job is still running."""


class Tee(io.StringIO):
    """Show what the install tool prints and keep it, to find out why a job failed."""
    def __init__(self, out):
        super().__init__()
        self.out = out

    def write(self, s):
        self.out.write(s)
        return super().write(s)

    def flush(self):
        self.out.flush()


def scrub(text: str, cl) -> str:
    """Take the instance and the user out of a message before it is written to a file."""
    host = cl.base.split("//")[-1]
    for secret in (cl.base, host, host.split(".")[0], os.environ.get("SN_USER", "")):
        if len(secret) > 2 and secret.lower() != "admin":
            text = re.sub(re.escape(secret), "<hidden>", text, flags=re.I)
    return re.sub(r"\s+", " ", text).strip()


def release(cl) -> str:
    try:
        rows = [flat(r) for r in cl.table("sys_properties", "name=glide.war", ["name", "value", "sys_id"])]
        return rows[0].get("value") or "" if rows else ""
    except (PermissionError, RuntimeError, OSError):
        return ""


class State:
    """What is on the instance right now."""
    def __init__(self, cl):
        self.plugins = ia.load_plugins(cl)
        self.apps, self.installed, self.problems = ia.load_apps(cl)
        self.tables = {r["name"] for r in ia.read_table(cl, "sys_db_object", ["name", "sys_id"]) if r.get("name")}

    def version(self, item: dict) -> str | None:
        """The installed version, "" when installed but unknown, None when not installed."""
        i = item["id"]
        if i in self.plugins:
            return (self.plugins[i].get("version") or "") if ia.is_active(self.plugins[i]) else None
        row = self.installed.get(i)
        if row and str(row.get("active")).lower() != "false":
            return row.get("version") or ""
        # some active plugins are missing from the instance's own plugin list: look for a table only they create
        if not row and i not in self.apps and item.get("proof_table") in self.tables:
            return ""
        return None


def save_pending(data: dict | None) -> None:
    if data is None:
        PENDING.unlink(missing_ok=True)
    else:
        PENDING.write_text(json.dumps(data, indent=1), encoding="utf-8")


def watch(cl, item_id: str, progress: str, result: str, minutes: int) -> tuple[bool, str]:
    """(installed, reason). Raises Stop when the job is still running."""
    tee = Tee(sys.stdout)
    with contextlib.redirect_stdout(tee):
        code = ia.watch(cl, progress, result, minutes)
    text = tee.getvalue()
    if code and "--resume" in text:
        raise Stop(f"the job for {item_id} has not finished or cannot be read. Run the same command again later.")
    save_pending(None)
    keep = [ln.strip() for ln in text.splitlines() if re.search(r"error|detail|fail|invalid|RESULT|cannot|not ", ln, re.I)]
    return code == 0, "; ".join(keep)[:500]


def install(cl, item: dict, minutes: int, name: str) -> tuple[str, str]:
    """Install one item. Returns (status, reason)."""
    packages, notes, errors = ia.resolve(cl, [item["id"]], item["demo_data"], False)
    if errors:
        return "not offered", f"{errors[0]}. {BY_HAND}"
    if not packages:
        note = "; ".join(notes)
        return ("not available" if "SKIPPED" in note else "already there"), note
    body = {"name": name, "notes": "Started by tools/setup_instance.py", "packages": packages}
    try:
        result = ia.post_install(cl, body)
    except SystemExit as e:
        msg = str(e)
        if re.search(r"HTTP (401|403|405)|No usable answer", msg):
            raise Stop(msg) from None
        return "failed", msg
    progress, res = ia.link_id(result, "progress"), ia.link_id(result, "results")
    if not progress:
        return "failed", "the instance returned no job id: " + json.dumps(result)[:300]
    save_pending({"id": item["id"], "progress": progress, "result": res})
    ok, why = watch(cl, item["id"], progress, res, minutes)
    return ("installed", "") if ok else ("failed", why)


def row_status(cl, item: dict) -> tuple[str, str]:
    """('' | 'missing' | 'unreadable', text) for the tables that should have rows."""
    counts = {t: cl.count(t) for t in item["rows"]}
    text = ", ".join(f"{t}: {'?' if c is None else c}" for t, c in counts.items())
    if any(c == 0 for c in counts.values()):
        return "missing", text
    return ("unreadable" if any(c is None for c in counts.values()) else ""), text


def tool(script: str, *args: str) -> tuple[int, str]:
    """Run another tool of this repo, show its output and return (exit code, output)."""
    p = subprocess.Popen([sys.executable, "-I", "-X", "utf8", str(ROOT / "tools" / script), *args], cwd=ROOT,
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace")
    lines = []
    for line in p.stdout:
        print("  " + line, end="", flush=True)
        lines.append(line)
    return p.wait(), "".join(lines)


def write_report(cl, data: dict, results: dict, extra: list[str], mode: str) -> None:
    by = {}
    for item in data["items"]:
        if item["id"] in results:
            by.setdefault(results[item["id"]]["status"], []).append(item)
    L = ["# Setup report", "", f"- Written: {time.strftime('%Y-%m-%d %H:%M')}", f"- Mode: {mode}"]
    L += [f"- {x}" for x in extra]
    L += ["", "| Status | Items |", "|---|---|"] + [f"| {s} | {len(by[s])} |" for s in ORDER if s in by]
    for s in ORDER:
        if s not in by:
            continue
        L += ["", f"## {s[0].upper() + s[1:]}", "", "| Item | Id | Version (reference) | Rows | Details |", "|---|---|---|---|---|"]
        for item in by[s]:
            r = results[item["id"]]
            why = r.get("why", "") + (f" {item['note']}" if s not in GOOD and item.get("note") else "")
            L.append(f"| {item['name']} | `{item['id']}` | {r.get('version') or '-'} ({item['version'] or 'unknown'}) | "
                     f"{r.get('rows') or '-'} | {scrub(why, cl).replace('|', '/') or '-'} |")
    L += ["", "## Cannot be installed on a developer instance", ""]
    L += [f"- {n} (`{i}`)" for i, n in data["not_available"].items()]
    REPORT.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--yes", action="store_true", help="really install and grant roles; without it only check")
    ap.add_argument("--only", default="", metavar="A,B", help="only these ids from setup/apps.json")
    ap.add_argument("--skip", default="", metavar="A,B", help="leave these ids out")
    ap.add_argument("--no-roles", action="store_true", help="do not grant roles")
    ap.add_argument("--export", metavar="NAME", help="afterwards export to sources/instance-NAME (takes long)")
    ap.add_argument("--any-instance", action="store_true", help="allow a host that is not dev<number>")
    ap.add_argument("--max-minutes", type=int, default=180, help="stop watching one job after this long (default 180)")
    args = ap.parse_args()
    data = json.loads(LIST.read_text(encoding="utf-8"))
    known = {i["id"] for i in data["items"]}
    only, skip = ({x.strip() for x in v.split(",") if x.strip()} for v in (args.only, args.skip))
    if (only | skip) - known:
        ap.error(f"not in setup/apps.json: {', '.join(sorted((only | skip) - known))}")
    if args.export and not re.fullmatch(r"[a-z0-9-]+", args.export):
        ap.error("--export needs a short name of lowercase letters, digits and -")
    if args.export and (ROOT / "sources" / f"instance-{args.export}").exists():
        ap.error(f"sources/instance-{args.export} exists already; choose another name")

    cl = make_client(False)
    if args.yes and not ia.DEV_HOST.fullmatch(cl.base) and not args.any_instance:
        print("Refused: this does not look like a developer instance (dev<number>). Use --any-instance to override.")
        return 2
    print("1. Reading the instance")
    try:
        state = State(cl)
    except ia.ReadError as e:
        print(f"  Cannot read {e}. Is the instance awake, and are SN_USER and SN_PASSWORD right? The user needs admin.")
        return 2
    build = release(cl)
    extra = [f"Release: {build or 'could not be read'}"]
    print(f"  release: {build or 'could not be read'}")
    if build and data["release"] not in build.lower():
        extra.append(f"WARNING: the list was made for the {data['release']} release. Tables and versions can differ.")
        print("  " + extra[-1])
    for p in state.problems:
        if p.startswith("sys_store_app") and state.apps:
            continue        # normal on developer instances; sys_remote_app has the list
        print(f"  note: could not read {p}")
    if any(p.startswith("sys_scope") for p in state.problems):
        print("  Without sys_scope the script cannot see what is installed. Check the user's admin role.")
        return 2
    if CICD in state.plugins and not ia.is_active(state.plugins[CICD]):
        print(f"  The install API is off. Activate the plugin {CICD} in the web interface first.")
        if args.yes:
            return 2

    items = [i for i in data["items"] if not only or i["id"] in only]
    results = {i["id"]: {"status": "skipped"} for i in items if i["id"] in skip}
    items = [i for i in items if i["id"] not in skip]
    stopped = ""

    print("2. Plugins and apps")
    if args.yes:
        try:
            if PENDING.exists():
                p = json.loads(PENDING.read_text(encoding="utf-8"))
                print(f"  A job for {p['id']} was still running. Watching it first.")
                ok, why = watch(cl, p["id"], p["progress"], p["result"], args.max_minutes)
                print(f"  {p['id']}: {'installed' if ok else 'failed, trying again below'}")
                state = State(cl)
            for n, item in enumerate(items, 1):
                head = f"  [{n}/{len(items)}] {item['name']} ({item['id']})"
                if state.version(item) is not None:
                    results[item["id"]] = {"status": "already there"}
                    print(f"{head}: already there")
                    continue
                print(f"{head}: installing", flush=True)
                try:
                    status, why = install(cl, item, args.max_minutes, f"Reference setup {item['id']}")
                except ia.ReadError as e:
                    raise Stop(f"cannot read {e}") from None
                results[item["id"]] = {"status": status, "why": why}
                print(f"{head}: {status}{'. ' + why if why else ''}")
                if status == "installed":      # its dependencies may be items further down the list
                    state = State(cl)
        except (Stop, ia.ReadError) as e:
            stopped = str(e)
        except KeyboardInterrupt:
            stopped = "interrupted"
        if stopped:
            print(f"  STOPPED: {stopped}")
            running = json.loads(PENDING.read_text(encoding="utf-8"))["id"] if PENDING.exists() else ""
            for item in items:
                if item["id"] not in results:
                    results[item["id"]] = {"status": "still running" if item["id"] == running else "not tried"}

    # Judge by the instance, not by what the jobs said.
    with contextlib.suppress(ia.ReadError):
        state = State(cl)
    for item in items:
        r = results.setdefault(item["id"], {"status": "already there"})
        version = state.version(item)
        r["version"] = version or ""
        if version is None:
            if r["status"] in ("installed", "already there"):
                blocked = "" if args.yes else ia.blocked(item["id"], state.apps, state.installed)
                offered = item["id"] in state.plugins or item["id"] in state.apps
                if args.yes:
                    r.update(status="failed", why="The job ended, but the item is not active on the instance. " + r.get("why", ""))
                elif blocked:
                    r.update(status="not available", why=blocked)
                else:
                    r.update(status="missing" if offered else "not offered", why="" if offered else BY_HAND)
        elif r["status"] in ("failed", "not tried", "not offered", "not available"):
            r["status"] = "already there"

    if args.yes and not args.no_roles and not stopped:
        print("3. Roles")
        if os.environ.get("SN_USER"):
            code, out = tool("grant_roles.py", "--match", "--yes", *(["--any-instance"] if args.any_instance else []))
            last = [ln for ln in out.splitlines() if ln.startswith(("RESULT", "PLAN"))]
            extra.append("Roles: " + (re.sub(r"^PLAN for .*?: ", "", last[-1]) if last else "see the output")
                         + ("" if code == 0 else " (not all; see SETUP.md, step 4)"))
        else:
            extra.append("Roles: not granted, because SN_USER is not set")
            print("  " + extra[-1])
    else:
        print("3. Roles: " + ("skipped" if args.yes else "not checked; they are granted with --yes"))
    print("4. Demo data")
    for item in items:
        r = results[item["id"]]
        if r["status"] in ("installed", "already there") and item["rows"]:
            bad, r["rows"] = row_status(cl, item)
            if bad:
                r["status"] = "installed, demo data missing" if bad == "missing" else "installed, rows not readable"
                r["why"] = DEMO_HINT if bad == "missing" else "Sign out and in again, or grant the app's read role."
    write_report(cl, data, results, extra, "install" if args.yes else "check only, nothing was changed")

    export_failed = False
    if args.export and not stopped:
        print("5. Export")
        out = f"sources/instance-{args.export}"
        for opts in (["--languages", "en", "--subclasses", "--counts"], ["--catalog"]):
            export_failed |= tool("export_instance.py", *opts, "--out", out)[0] != 0
        print(f"  {'Export incomplete, see above.' if export_failed else 'Exported to ' + out}")

    print("\nRESULT")
    todo = 0
    for s in ORDER:
        hit = [i["id"] for i in data["items"] if results.get(i["id"], {}).get("status") == s]
        if hit:
            todo += 0 if s in GOOD else len(hit)
            print(f"  {len(hit):3} {s}" + ("" if s in GOOD else ": " + ", ".join(hit)))
    print(f"Report: {REPORT.relative_to(ROOT).as_posix()}")
    if todo and not args.yes:
        print("Nothing was changed. Add --yes to install what is missing.")
    return 2 if stopped else 1 if todo or export_failed else 0


if __name__ == "__main__":
    sys.exit(main())
