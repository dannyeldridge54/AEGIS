"""Daily backup: the records, the ledger, the owner key and the settings, copied to a second folder; the last 7 days are kept.
Databases are copied with SQLite's own backup call, so a copy is consistent even while CubeMind is writing.
Also reports free disk space, so the page can warn before the drive fills."""
import shutil, sqlite3, time
from pathlib import Path

KEEP = 7

def default_dir(home):
    second = Path.home() / 'CubeMind_backups'                 # a folder outside the app's own folder, if it exists
    return (second / 'app') if second.is_dir() else (Path(home) / 'backups')

def run(home, dest=None, keep=KEEP):
    home = Path(home); dest = Path(dest) if dest else default_dir(home)
    day = dest / time.strftime('%Y-%m-%d'); day.mkdir(parents=True, exist_ok=True); copied = []
    for name in ('cubemind.sqlite', 'ledger.sqlite'):
        src = home / name
        if src.exists():
            a = sqlite3.connect(str(src)); b = sqlite3.connect(str(day / name))
            try: a.backup(b)
            finally: b.close(); a.close()
            copied.append(name)
    for name in ('owner.key', 'config.json'):
        if (home / name).exists(): shutil.copy2(home / name, day / name); copied.append(name)
    days = sorted(p for p in dest.iterdir() if p.is_dir() and len(p.name) == 10)
    for old in days[:-keep]: shutil.rmtree(old, ignore_errors=True)
    return {'folder': str(day), 'copied': copied, 'kept_days': min(len(days), keep), 'when': time.time()}

def disk(home):
    u = shutil.disk_usage(str(home)); free = u.free / u.total
    return {'free_gb': round(u.free / 1e9, 1), 'free_share': round(free, 3), 'warning': free < 0.08}
