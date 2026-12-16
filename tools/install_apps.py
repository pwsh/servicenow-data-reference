"""List and install plugins and store apps on a ServiceNow DEVELOPER instance, optionally with demo data.

Uses the CI/CD API (plugin com.glide.continuousdelivery), batch install:
  POST /api/sn_cicd/app/batch/install            starts one background job for all packages
  GET  /api/sn_cicd/progress/{id}                polled until the job ends
  GET  /api/sn_cicd/app/batch/results/{id}       state per package

THIS CHANGES THE INSTANCE. Without --yes it only prints the plan. The install request is sent once and never
repeated automatically. Instances whose host is not dev<number>.service-now.com need --any-instance.

Credentials come from the same environment variables as tools/export_instance.py: SN_INSTANCE, SN_USER,
SN_PASSWORD (or SN_TOKEN). The user needs the admin or sn_cicd.sys_ci_automation role.

Usage:
  python -I tools/install_apps.py --list grc                 # plugins and apps whose name or id contains "grc"
  python -I tools/install_apps.py --list grc --installed     # include what is already installed
  python -I tools/install_apps.py --show sn_risk             # full records of one app or plugin
  python -I tools/install_apps.py --install com.snc.grc_policy_dep,sn_risk --demo-data          # plan only
  python -I tools/install_apps.py --install com.snc.grc_policy_dep,sn_risk --demo-data --yes    # install
  python -I tools/install_apps.py --resume <progress id>:<result id>    # watch a job again
  python -I tools/install_apps.py --rows sn_risk,sn_grc      # row count of every table of these scopes

  python -I tools/install_apps.py --updates                  # installed apps that have a newer version

An installed app named in --install is upgraded to the newest version listed, or to scope@version.
Demo data has to be chosen when an app is FIRST installed. The API refuses an app that is already at the requested
version ("no upgrade necessary"), so this script cannot add demo data to it later; ServiceNow's workaround is
Now Support article KB0722909. --reinstall therefore applies to plugins only.

Some store apps are not offered on developer instances (for example sn_eam, sn_hamp). --list marks them BLOCKED and
--install skips them, also when only a dependency is blocked, because one such app makes the whole batch fail.

A package is a plugin id (com.snc.x), an app scope (sn_x), scope@version, or <app sys_id>@version.

--list works on a Brazil developer instance: sys_remote_app is readable, sys_store_app answers HTTP 403.
Installing plugins is verified (2026-12-16). Not verified yet: installing a store app, whether an upgrade loads demo data,
and whether --reinstall loads demo data for an active plugin.
Standard library only.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent))
from export_instance import Client, flat, make_client  # noqa: E402

PLUGIN_FIELDS = ["id", "name", "active", "version", "requires", "sys_id"]
APP_FIELDS = ["name", "scope", "version", "latest_version", "active", "sys_id",
              "block_install", "indicators", "dependencies"]
APP_TABLES = ["sys_remote_app", "sys_store_app"]     # available apps first, then known store apps
SYS_ID = re.compile(r"[0-9a-f]{32}")
DEV_HOST = re.compile(r"https://dev\d+\.service-now\.com")
POLL_S = 15
MAX_OUTAGE_S = 900      # the instance can stop answering for a while during an install
DONE = {"2": "Successful", "3": "Failed", "4": "Canceled"}


class ReadError(Exception):
    pass


def read_table(cl: Client, table: str, fields: list[str]) -> list[dict]:
    try:
        return [flat(r) for r in cl.table(table, "", fields)]
    except (PermissionError, RuntimeError, OSError) as e:
        raise ReadError(f"{table}: {str(e).split(':')[0]}") from None


def vkey(v: str) -> tuple:
    return tuple(int(x) for x in re.findall(r"\d+", v or ""))


def load_plugins(cl) -> dict[str, dict]:
    return {r["id"]: r for r in read_table(cl, "v_plugin", PLUGIN_FIELDS) if r.get("id")}


def load_apps(cl) -> tuple[dict[str, list[dict]], dict[str, dict], list[str]]:
    """({scope: rows, newest first}, {installed scope: sys_scope row}, problems)."""
    apps, problems = {}, []
    for t in APP_TABLES:
        try:
            for r in read_table(cl, t, APP_FIELDS):
                if r.get("scope"):
                    r["_table"] = t
                    r["_version"] = r.get("latest_version") or r.get("version") or ""
                    apps.setdefault(r["scope"], []).append(r)
        except ReadError as e:
            problems.append(str(e))
    for rows in apps.values():
        rows.sort(key=lambda r: vkey(r["_version"]), reverse=True)
    installed = {}
    try:
        installed = {r["scope"]: r for r in read_table(cl, "sys_scope", ["name", "scope", "version", "active", "sys_id"])
                     if r.get("scope") and r["scope"] != "global"
                     # A removed or never installed store app can leave an inactive record without a version.
                     and (r.get("version") or str(r.get("active")).lower() != "false")}
    except ReadError as e:
        problems.append(str(e))
    return apps, installed, problems


def blocked(scope: str, apps: dict, installed: dict, path: tuple = ()) -> str:
    """Why this app cannot be installed here, or "". Follows its dependencies, because one blocked app fails a batch."""
    row = next((r for r in apps.get(scope, []) if r["_table"] == "sys_remote_app"), None)
    if not row or scope in path:
        return ""
    if str(row.get("block_install")).lower() == "true":
        try:
            why = "; ".join(i.get("tooltip") or i.get("message") or "" for i in json.loads(row.get("indicators") or "[]")
                            if i.get("type") == "error")
        except (ValueError, AttributeError, TypeError):
            why = ""
        return why or "the store blocks its installation on this instance"
    for dep in (row.get("dependencies") or "").split(","):
        name, _, version = dep.strip().partition(":")
        if not name or version == "sys" or (name in installed and vkey(installed[name].get("version")) >= vkey(version)):
            continue      # a plugin, or already there
        why = blocked(name, apps, installed, path + (scope,))
        if why:
            return f"needs {name}: {why}"
    return ""


def is_active(plugin: dict) -> bool:
    return str(plugin.get("active")).lower() in ("active", "true")


def cmd_list(cl, text: str, with_installed: bool) -> int:
    text = text.lower()
    plugins = load_plugins(cl)
    apps, installed, problems = load_apps(cl)
    print("PLUGINS")
    n = 0
    for pid, r in sorted(plugins.items()):
        if text in f"{pid} {r.get('name')}".lower() and (with_installed or not is_active(r)):
            n += 1
            print(f"  {'active  ' if is_active(r) else 'inactive'}  {pid}  |  {r.get('name')}  {r.get('version') or ''}")
    print(f"  {n} shown of {len(plugins)}\nAPPS")
    n = 0
    for scope, rows in sorted(apps.items()):
        r = rows[0]
        if text in f"{scope} {r.get('name')}".lower() and (with_installed or scope not in installed):
            n += 1
            have = f"installed {installed[scope].get('version') or ''}" if scope in installed else "available"
            why = "" if scope in installed else blocked(scope, apps, installed)
            print(f"  {'BLOCKED' if why else have:20}  {scope}  |  {r.get('name')}  {r['_version']}  ({r['_table']})"
                  + (f"  {why}" if why else ""))
    print(f"  {n} shown of {len(apps)}")
    for p in problems:
        print(f"  could not read {p}")
    if any(p.startswith("sys_remote_app") for p in problems):
        print("  Apps that are not installed cannot be listed. Look one up in the browser (sys_remote_app_list.do)\n"
              "  and install it as <app sys_id>@<version>.")
    return 0


def cmd_updates(cl, text: str) -> int:
    """Installed apps with a newer version in sys_remote_app / sys_store_app. Plugins have no version to compare."""
    text = text.lower()
    apps, installed, problems = load_apps(cl)
    if not installed or not apps:
        print("Cannot compare versions: " + ("; ".join(problems) or "no apps returned"))
        return 1
    known = [s for s in installed if s in apps]
    newer = [s for s in sorted(known) if text in f"{s} {apps[s][0].get('name')}".lower()
             and vkey(apps[s][0]["_version"]) > vkey(installed[s].get("version") or "")]
    print("UPDATES")
    for s in newer:
        print(f"  {installed[s].get('version') or '?':>10} -> {apps[s][0]['_version']:10}  {s}  |  {apps[s][0].get('name')}")
    print(f"  {len(newer)} shown. {len(known)} of {len(installed)} installed scopes are listed with an available version; "
          "the others could not be checked.")
    for p in problems:
        print(f"  could not read {p}")
    return 0


def cmd_show(cl, key: str) -> int:
    found = False
    for t in ["v_plugin"] + APP_TABLES + ["sys_scope"]:
        try:
            rows = read_table(cl, t, [])      # no field list: every field
        except ReadError as e:
            print(f"could not read {e}")
            continue
        # Filter here: the Table API silently ignores query terms on fields that do not exist.
        for r in rows:
            if key in (r.get("id"), r.get("scope"), r.get("sys_id")):
                found = True
                print(f"== {t}\n" + json.dumps({k: v for k, v in sorted(r.items()) if v not in ("", None)},
                                               indent=1, ensure_ascii=False))
    if not found:
        print(f"nothing found for {key!r}")
    return 0 if found else 1


def resolve(cl, specs: list[str], demo: bool, reinstall: bool) -> tuple[list[dict], list[str], list[str]]:
    """(packages for the request, notes, errors)."""
    packages, notes, errors, seen = [], [], [], set()
    plugins = load_plugins(cl)
    apps, installed, problems = ({}, {}, [])
    if any(s.partition("@")[0] not in plugins for s in specs):
        apps, installed, problems = load_apps(cl)
    for spec in specs:
        key, _, version = spec.partition("@")
        if key in seen:
            continue
        seen.add(key)
        if key in plugins:
            p = plugins[key]
            if version:
                notes.append(f"{key}: a plugin has no selectable version; @{version} ignored")
            if is_active(p) and not reinstall:
                notes.append(f"{key}: already active, skipped (--reinstall sends it anyway)")
                continue
            packages.append({"id": key, "type": "plugin", "load_demo_data": demo, "notes": p.get("name") or key})
        elif SYS_ID.fullmatch(key):
            if not version:
                errors.append(f"{key}: an app sys_id needs a version, as {key}@1.2.3")
                continue
            packages.append({"id": key, "type": "application", "load_demo_data": demo,
                             "requested_version": version, "notes": key})
        elif key in apps or key in installed:
            # An installed app may be missing from sys_remote_app; its sys_scope row is the app record itself.
            inst = installed.get(key)
            r = inst or apps[key][0]
            have = (inst or {}).get("version") or ""
            version = version or (apps[key][0]["_version"] if key in apps else have)
            if not SYS_ID.fullmatch(r.get("sys_id") or "") or not version:
                errors.append(f"{key}: the record has no usable sys_id or version; run --show {key}")
                continue
            if inst and vkey(have) >= vkey(version):
                notes.append(f"{key}: {have} already installed, skipped (the API refuses the same version)"
                             + ("; for demo data see KB0722909 on Now Support" if demo else ""))
                continue
            why = blocked(key, apps, installed)
            if why:
                notes.append(f"{key}: SKIPPED, cannot be installed here ({why})")
                continue
            if inst:
                notes.append(f"{key}: {have} is installed; this CHANGES it to {version}")
            packages.append({"id": r["sys_id"], "type": "application", "load_demo_data": demo,
                             "requested_version": version, "notes": f"{r.get('name')} ({key})"})
        else:
            errors.append(f"{key}: not found among plugins or apps" + (f" (could not read {'; '.join(problems)})" if problems else ""))
    return packages, notes, errors


def cmd_rows(cl, scopes: list[str]) -> int:
    """Row counts, to compare before and after loading demo data. A parent table's count includes its children."""
    tables = read_table(cl, "sys_db_object", ["name", "sys_scope.scope", "sys_id"])
    for scope in scopes:
        names = sorted(r["name"] for r in tables if r.get("sys_scope.scope") == scope and r.get("name"))
        counts = [(n, cl.count(n)) for n in names]
        print(f"{scope}: {len(names)} tables, {sum(1 for _, c in counts if c)} with rows")
        for n, c in counts:
            if c != 0:
                print(f"  {'unreadable' if c is None else c:>10}  {n}")
    return 0


def post_install(cl, body: dict) -> dict:
    """Send the install request exactly once. No retry: a lost answer may still have started the job."""
    req = urllib.request.Request(cl.base + "/api/sn_cicd/app/batch/install", data=json.dumps(body).encode("utf-8"),
                                 method="POST", headers={"Authorization": cl.auth, "Accept": "application/json",
                                                         "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            return json.loads(r.read().decode("utf-8"))["result"]
    except urllib.error.HTTPError as e:
        hint = {401: "wrong user or password", 403: "the user needs admin or sn_cicd.sys_ci_automation",
                405: "the CI/CD API is switched off on this instance"}.get(e.code, "")
        sys.exit(f"Install request failed: HTTP {e.code} {hint}\n{e.read().decode('utf-8', 'replace')[:600]}")
    except (OSError, ValueError, KeyError) as e:
        sys.exit(f"No usable answer to the install request ({type(e).__name__}). It may have started anyway.\n"
                 "Check sys_batch_install_plan_list.do on the instance before trying again.")


def link_id(result: dict, name: str) -> str:
    v = str(((result.get("links") or {}).get(name) or {}).get("id") or "")
    return v if SYS_ID.fullmatch(v) else ""


def watch(cl, progress_id: str, result_id: str, max_minutes: int) -> int:
    start, last_ok, last_line, status = time.time(), time.time(), "", None
    resume = f"python -I tools/install_apps.py --resume {progress_id}:{result_id}"
    while True:
        try:
            r = cl.get(f"/api/sn_cicd/progress/{progress_id}", {})["result"]
            last_ok, status = time.time(), str(r.get("status"))
            line = f"{r.get('status_label')} {r.get('percent_complete')}% {r.get('status_message') or ''}".strip()
            if line != last_line:
                print(f"  {int(time.time() - start):5}s  {line}", flush=True)
                last_line = line
            if status in DONE:
                for k in ("status_detail", "error"):
                    if r.get(k):
                        print(f"  {k}: {str(r[k])[:600]}")
                break
        except PermissionError as e:
            print(f"  {e}\n  The job may still be running. Resume with: {resume}")
            return 1
        except (RuntimeError, OSError, ValueError, KeyError) as e:
            if time.time() - last_ok > MAX_OUTAGE_S:
                print(f"  No answer for {MAX_OUTAGE_S // 60} minutes ({type(e).__name__}). Resume with: {resume}")
                return 1
            if last_line != "waiting":
                print("  no answer from the instance, still waiting", flush=True)
                last_line = "waiting"
        if time.time() - start > max_minutes * 60:
            print(f"  Still running after {max_minutes} minutes. Resume with: {resume}")
            return 1
        time.sleep(POLL_S)
    if not result_id:
        return 0 if status == "2" else 1
    try:
        res = cl.get(f"/api/sn_cicd/app/batch/results/{result_id}", {})["result"]
    except (PermissionError, RuntimeError, OSError, ValueError, KeyError) as e:
        print(f"  Job ended, but its results could not be read ({e}). Try: {resume}")
        return 1
    plan = res.get("batch_plan") or {}
    items = res.get("batch_items") or []
    print(f"RESULT  {plan.get('state')}")
    for i in items:
        print(f"  {i.get('state'):12} {i.get('name')} {i.get('version') or ''}  {i.get('status_message') or ''}".rstrip())
    ok = status == "2" and plan.get("state") == "Installed" and all(i.get("state") == "Installed" for i in items)
    if not ok and any(i.get("state") == "Ready" for i in items):
        print("  Ready means checked but not installed. Send those packages again without the invalid ones.")
    print("All packages installed. You can run the exports now." if ok else "Not everything was installed; see above.")
    return 0 if ok else 1


def cmd_install(cl, args) -> int:
    specs = [s.strip() for s in args.install.split(",") if s.strip()]
    packages, notes, errors = resolve(cl, specs, args.demo_data, args.reinstall)
    print(f"PLAN for {cl.base}")
    for p in packages:
        print(f"  {p['type']:11} {p['notes']}  {p.get('requested_version', '')}  [{p['id']}]  "
              f"demo data: {'yes' if p['load_demo_data'] else 'no'}")
    for n in notes:
        print(f"  note: {n}")
    for e in errors:
        print(f"  ERROR {e}")
    if errors:
        return 1
    if not packages:
        print("  Nothing to install.")
        return 0
    if not args.yes:
        print("Nothing was sent. Add --yes to install.")
        return 0
    if not DEV_HOST.fullmatch(cl.base) and not args.any_instance:
        print("Refused: this does not look like a developer instance (dev<number>). Use --any-instance to override.")
        return 1
    result = post_install(cl, {"name": args.name, "notes": "Started by tools/install_apps.py", "packages": packages})
    progress_id, result_id = link_id(result, "progress"), link_id(result, "results")
    if not progress_id:
        print("The instance returned no progress id: " + json.dumps(result)[:600])
        return 1
    print(f"Started. Safe to stop watching; resume with --resume {progress_id}:{result_id}")
    return watch(cl, progress_id, result_id, args.max_minutes)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    what = ap.add_mutually_exclusive_group(required=True)
    what.add_argument("--list", metavar="TEXT", nargs="?", const="", help='plugins and apps whose name or id contains TEXT (all without TEXT)')
    what.add_argument("--updates", metavar="TEXT", nargs="?", const="", help='installed apps with a newer version (all without TEXT)')
    what.add_argument("--show", metavar="ID", help="print every field of one plugin or app")
    what.add_argument("--install", metavar="A,B", help="comma-separated packages")
    what.add_argument("--resume", metavar="PROGRESS:RESULT", help="watch a job that was started earlier")
    what.add_argument("--rows", metavar="SCOPE,SCOPE", help="count the rows of every table of these app scopes")
    ap.add_argument("--installed", action="store_true", help="with --list: include what is already installed")
    ap.add_argument("--demo-data", action="store_true", help="load demo data for every package in the plan")
    ap.add_argument("--reinstall", action="store_true", help="also send plugins that are already active")
    ap.add_argument("--yes", action="store_true", help="really install; without it only the plan is printed")
    ap.add_argument("--any-instance", action="store_true", help="allow a host that is not dev<number>")
    ap.add_argument("--name", default="Reference export packages", help="name of the batch on the instance")
    ap.add_argument("--max-minutes", type=int, default=180, help="stop watching after this long (default 180)")
    args = ap.parse_args()
    if args.resume:
        progress_id, _, result_id = args.resume.partition(":")
        if not SYS_ID.fullmatch(progress_id) or (result_id and not SYS_ID.fullmatch(result_id)):
            ap.error("--resume needs the ids printed when the job started")
    cl = make_client(False)
    try:
        if args.list is not None:
            return cmd_list(cl, args.list, args.installed)
        if args.updates is not None:
            return cmd_updates(cl, args.updates)
        if args.rows:
            return cmd_rows(cl, [s.strip() for s in args.rows.split(",") if s.strip()])
        if args.show:
            return cmd_show(cl, args.show)
        if args.resume:
            return watch(cl, progress_id, result_id, args.max_minutes)
        return cmd_install(cl, args)
    except ReadError as e:
        sys.exit(f"Could not read {e}. Check SN_USER/SN_PASSWORD and the user's roles.")


if __name__ == "__main__":
    sys.exit(main())
