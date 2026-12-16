# Set up a new developer instance

How to bring an empty ServiceNow developer instance to the state of the one this reference was checked on: the same plugins and apps, demo data, roles and exports. Most of it is done by one script, [tools/setup_instance.py](tools/setup_instance.py). It compares the instance with [setup/apps.json](setup/apps.json) (54 plugins and apps) and does only what is missing, so you can run it again at any time.

The check was run on the reference instance on 2026-12-16 and found all 54 items. Installing was tested on a simulated instance only, not yet on a new real one.

## 1. Get an instance (by hand)
- Request a **Brazil** developer instance at https://developer.servicenow.com and wait until it is ready.
- Open it once in the browser and sign in as the administrator. A sleeping instance does not answer the script.
- You need Python 3.10 or newer. No packages are needed.

## 2. Set the sign-in data (by hand)
In PowerShell, in the folder of this repository. The values stay in this window only and are never written to a file.

```powershell
$env:SN_INSTANCE = "dev12345"          # your instance
$env:SN_USER     = "admin"
$env:SN_PASSWORD = Read-Host "Password" -MaskInput
```

`-MaskInput` needs PowerShell 7.

## 3. Check, then install
```powershell
python -I tools/setup_instance.py          # changes nothing, shows what is missing
python -I tools/setup_instance.py --yes    # installs, grants roles, checks demo data
```

- Every item is its own job, so one failure does not stop the others. The first run can take long, because large apps install one after another.
- You can stop with Ctrl+C. The job on the instance goes on, and the next run picks it up.
- Some plugins, such as Discovery, may be reported as **not offered**. Install those in the web interface (All > System Applications > All Available Applications), with demo data if it is offered. Then run the script again.
- To leave something out use `--skip`, to do only some items use `--only`, both with ids from `setup/apps.json`. CSDM Activation (`com.snc.cmdb.csdm.activation`) changes life-cycle settings; skip it if you want the standard behavior.

## 4. Roles
The script gives your user the admin roles of all installed apps. Sign out and in again afterwards.

- Some roles with high security can only be granted in the web interface, after you elevate to `security_admin` (user menu > Elevate role).
- Five admin roles are meant for external users and are left out on purpose. They collide with `snc_internal`, which administrators have. Do not remove that role.

## 5. Demo data
Demo data can only be chosen when an app is installed for the first time. The script asks for it then and checks afterwards that the expected tables have rows. Items with the status **demo data missing** need one step by hand: open the app in the application manager and load its demo data there. ServiceNow describes this in Now Support article KB0722909.

Run the script again to confirm.

## 6. Read the report
`setup/report.md` is rewritten on every run. It holds no instance address and no user name, and git ignores it.

| Status | What to do |
|---|---|
| already there, installed | Nothing |
| missing | Run with `--yes` |
| failed | Read the reason, then run again. Failed items are tried again |
| not offered | Install in the web interface, then run again |
| not available | ServiceNow blocks it on developer instances. Nothing to do |
| demo data missing | Step 5 |
| rows not readable | Sign out and in again, then check the roles in step 4 |
| still running, not tried | Run the same command again later |

If the script keeps watching a job that no longer exists, delete `setup/pending.json`.

The newest offered version is installed. The report shows it next to the version used here, so you can see where the two instances differ.

## 7. Export (optional)
```powershell
python -I tools/setup_instance.py --export new
```

This writes the tables of this reference and a list of all apps to `sources/instance-new`. The name must be new. Do not commit the large files; git ignores them already. How to merge an export is in the [README](README.md).

## Change the list
Edit `setup/apps.json`. Its `fields` entry explains each value. Keep dependencies above the apps that need them.
