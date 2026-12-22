"""Join the four multipart archives without overwriting existing files."""
from pathlib import Path
from hashlib import sha256

ROOT = Path(__file__).resolve().parent

def read_original(name):
    original = ROOT / name
    if original.parent != ROOT / "files":
        raise ValueError(name)
    chunks = sorted((ROOT / "parts").glob(original.name + ".[0-9][0-9][0-9]"))
    if not chunks:
        return original.read_bytes()
    if [p.suffix for p in chunks] != [f".{i:03d}" for i in range(1, len(chunks)+1)]:
        raise ValueError(f"Missing part of {name}")
    return b"".join(p.read_bytes() for p in chunks)

def restore():
    for row in (ROOT / "SHA256SUMS").read_text().splitlines():
        digest, name = row.split("  ", 1)
        output = ROOT / name
        if output.exists():
            if sha256(output.read_bytes()).hexdigest() != digest:
                raise ValueError(f"Existing file differs, keeping {name}")
            continue
        data = read_original(name)
        if sha256(data).hexdigest() != digest:
            raise ValueError(f"Missing or incorrect parts for {name}")
        with output.open("xb") as stream:
            stream.write(data)
        print(f"Restored {name}")

if __name__ == "__main__":
    restore()
