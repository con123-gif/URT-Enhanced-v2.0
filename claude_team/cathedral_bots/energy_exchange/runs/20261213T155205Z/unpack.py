"""Verify and unpack the exact executed checkpoint; run in its GitHub run directory."""
import base64,hashlib,io,pathlib,zipfile
p=pathlib.Path(__file__).resolve().parent
raw=base64.b64decode((p/'replay_bundle.b64').read_text())
assert hashlib.sha256(raw).hexdigest()=='a4924e990686465c19a6593d370964b117efb03ee153df3a8f6ae76113603eed'
with zipfile.ZipFile(io.BytesIO(raw)) as z:
    assert all(pathlib.PurePosixPath(x).name==x for x in z.namelist())
    d=p/'replay'
    d.mkdir(exist_ok=False)
    z.extractall(d)
    for l in (d/'SHA256SUMS').read_text().splitlines():
        h,name=l.split()
        assert hashlib.sha256((d/name).read_bytes()).hexdigest()==h,name
print('verified archive and replay checksums')
