"""Check the worker snapshot and reconstruct split ZIPs outside the repository if desired."""
import csv
import hashlib
import io
from pathlib import Path
import sys
import zipfile

def require(test, path):
    if not test:
        raise ValueError(f"Missing or changed file: {path}")

def main():
    home=Path(__file__).resolve().parent
    dest=Path(sys.argv[1]) if len(sys.argv)>1 else None
    if dest is not None:
        dest.mkdir(exist_ok=True,parents=True)
    with (home/"index.csv").open(newline="",encoding="utf8") as f:
        index=list(csv.DictReader(f))
    total=0
    for entry in (home/"bundles.sha256").read_text().splitlines():
        expected,name=entry.split()
        files=sorted(home.glob(name+".part*")) or [home/name]
        data=b"".join(p.read_bytes() for p in files)
        require(hashlib.sha256(data).hexdigest()==expected,name)
        items={r["file"]:r for r in index if r["package"]==name}
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            require(sorted(z.namelist())==sorted(items),name)
            for fname,r in items.items():
                b=z.read(fname)
                require(len(b)==int(r["bytes"]) and hashlib.sha256(b).hexdigest()==r["sha256"],fname)
        total+=len(items)
        if dest is not None:
            out=dest/name
            if out.exists():
                require(out.read_bytes()==data,out)
            else:
                with out.open("xb") as f:
                    f.write(data)
        print(name,len(items))
    require(total==len(index),"index.csv")
    print("Verified",total,"worker files")

if __name__=="__main__":
    main()
