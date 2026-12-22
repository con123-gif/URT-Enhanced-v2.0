"""Recheck the archived bytes, scalar identity and saved growth results."""
from pathlib import Path
import hashlib
from io import BytesIO
from restore import read_original
import subprocess
import sys
import tempfile
import zipfile

root = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Run with Python assertions enabled")
rows = (root / "SHA256SUMS").read_text().splitlines()
names = set()
archives = 0
for row in rows:
    checksum, name = row.split("  ", 1)
    file = root / name
    if file.parent != root / "files" or file in names:
        raise ValueError(name)
    names.add(file)
    data = read_original(name)
    if hashlib.sha256(data).hexdigest() != checksum:
        raise ValueError("Checksum mismatch in " + name)
    if file.suffix == ".zip":
        archives += 1
        with zipfile.ZipFile(BytesIO(data)) as z:
            broken = z.testzip()
            if broken is not None:
                raise ValueError(f"Damaged {name} member {broken}")
if len(names) != 116 or archives != 60:
    raise ValueError("Incomplete inventory")
print(f"Checked {len(names)} files and {archives} ZIPs", flush=True)
subprocess.run([sys.executable, str(root / "files/URT_closure.py")], check=True)
with tempfile.TemporaryDirectory() as d, zipfile.ZipFile(root / "files/URT_site15.zip") as z:
    for member in ["verify.py", "orders.csv", "wait_1e-10.csv", "wait_1e-12.csv"]:
        (Path(d) / member).write_bytes(z.read(member))
    subprocess.run([sys.executable, "verify.py"], cwd=d, check=True)
