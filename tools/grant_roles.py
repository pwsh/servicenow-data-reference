"""Give one user the admin roles of installed apps on a ServiceNow DEVELOPER instance, so exports can read more tables.

THIS CHANGES THE INSTANCE (one sys_user_has_role row per role). Without --yes it only prints the plan.
Instances whose host is not dev<number>.service-now.com need --any-instance.

Credentials come from the same environment variables as tools/export_instance.py: SN_INSTANCE, SN_USER,
SN_PASSWORD (or SN_TOKEN, which needs --user). That user needs the admin role.

Usage:
  python -I tools/grant_roles.py --match sn_hr,sn_si          # plan: admin roles whose name contains sn_hr or sn_si
  python -I tools/grant_roles.py --match sn_hr,sn_si --yes    # grant them
  python -I tools/grant_roles.py --match                      # plan: admin roles of every app
  python -I tools/grant_roles.py --roles sn_si.read --yes     # exact role names, admin or not

--match picks roles whose last name part is admin or ends in _admin (sn_x.admin, x_admin). Roles the user already
has, directly or through another role or group, are skipped. security_admin is never picked by --match; some
high-security roles can only be granted in the web interface after elevating to security_admin.
Admin roles meant for external users (for example customer_account_admin) contain snc_external. The platform refuses
them for a user who has snc_internal ("explicit role collision"). That is expected: do not remove snc_internal. --match leaves the five known ones out.
Sign out and in again (web interface) before judging the new access.
Verified on a Brazil developer instance (2026-12-16). Standard library only.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent))
from export_instance import flat, make_client  # noqa: E402

DEV_HOST = re.compile(r"https://dev\d+\.service-now\.com")
ADMIN = re.compile(r"(^|[._])admin$")
# Roles that restrict the holder or open the security settings: never picked by pattern, refused or warned by name.
# Admin roles for external users. They contain snc_external and collide with the administrator's snc_internal.
EXTERNAL = {"customer_account_admin", "sn_customerservice.customer_admin", "sn_customerservice.partner_admin",
            "sn_esm_partner_admin", "sn_esm_user_admin"}
NEVER = re.compile(r"read_?only|external|^(security_admin|maint|nobody|public)$")


def read(cl, table, query, fields):
    try:
        return [flat(r) for r in cl.table(table, query, fields)]
    except (PermissionError, RuntimeError, OSError) as e:
        sys.exit(f"Cannot read {table}: {e}")


def grant(cl, user_id: str, role_id: str) -> str:
    """One POST, never repeated. Returns '' or the reason it failed."""
    req = urllib.request.Request(cl.base + "/api/now/table/sys_user_has_role?sysparm_fields=sys_id",
                                 data=json.dumps({"user": user_id, "role": role_id}).encode(), method="POST",
                                 headers={"Authorization": cl.auth, "Accept": "application/json",
                                          "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            r.read()
        return ""
    except urllib.error.HTTPError as e:
        return f"HTTP {e.code} {e.read().decode('utf-8', 'replace')[:200]}"
    except OSError as e:
        return type(e).__name__


def main() -> int:
    ap = argparse.ArgumentParser(description="Grant app admin roles to one user (developer instance)")
    ap.add_argument("--match", metavar="TEXT,TEXT", nargs="?", const="", help='admin roles whose name contains one of the texts (all without TEXT)')
    ap.add_argument("--roles", metavar="A,B", help="exact role names")
    ap.add_argument("--user", default=os.environ.get("SN_USER", ""), help="user_name to grant to (default SN_USER)")
    ap.add_argument("--yes", action="store_true", help="really grant; without it only the plan is printed")
    ap.add_argument("--any-instance", action="store_true", help="allow a host that is not dev<number>")
    args = ap.parse_args()
    if args.match is None and not args.roles:
        ap.error("give --match or --roles")
    if not args.user or "^" in args.user:
        ap.error("give --user (a user_name)")

    cl = make_client(False)
    users = read(cl, "sys_user", f"user_name={args.user}", ["sys_id", "user_name"])
    if len(users) != 1:
        sys.exit(f"{len(users)} users with user_name {args.user!r}")
    uid = users[0]["sys_id"]
    roles = {r["name"]: r["sys_id"] for r in read(cl, "sys_user_role", "", ["sys_id", "name"]) if r.get("name")}
    held = lambda: {r["role"] for r in read(cl, "sys_user_has_role", f"user={uid}", ["sys_id", "role", "state"])
                    if r.get("state") in (None, "", "active")}
    have = held()

    picked, errors = set(), []
    if args.match is not None:
        texts = [t.strip() for t in args.match.split(",") if t.strip()]
        picked = {n for n in roles if ADMIN.search(n) and n not in EXTERNAL and not NEVER.search(n) and (not texts or any(t in n for t in texts))}
    for n in (x.strip() for x in (args.roles or "").split(",") if x.strip()):
        if n not in roles:
            errors.append(f"{n}: no such role")
        elif NEVER.search(n):
            errors.append(f"{n}: can restrict the account or open security settings; grant it by hand if you need it")
        else:
            picked.add(n)
    todo = sorted(n for n in picked if roles[n] not in have)
    print(f"PLAN for {cl.base}, user {args.user}: {len(todo)} roles to grant, {len(picked) - len(todo)} already held")
    for n in todo:
        print(f"  {n}")
    for e in errors:
        print(f"  ERROR {e}")
    if errors:
        return 1
    if not todo:
        return 0
    if not args.yes:
        print("Nothing was sent. Add --yes to grant.")
        return 0
    if not DEV_HOST.fullmatch(cl.base) and not args.any_instance:
        print("Refused: this does not look like a developer instance (dev<number>). Use --any-instance to override.")
        return 1
    why = {n: grant(cl, uid, roles[n]) for n in todo}
    have = held()                           # trust the instance, not the POST answers
    missing = [n for n in todo if roles[n] not in have]
    print(f"RESULT  {len(todo) - len(missing)} granted, {len(missing)} not granted")
    for n in missing:
        print(f"  {n}: {why[n] or 'accepted, but the role is not on the user'}")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
