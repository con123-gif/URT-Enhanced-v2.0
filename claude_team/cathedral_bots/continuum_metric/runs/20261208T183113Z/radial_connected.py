"""Independent dynamic radial extension; same full-volume operator."""
from pathlib import Path
exec(Path(__file__).with_name('connected_volume.py').read_text().split('# Ring all-single validation')[0])
connected(4,4,4,(.5,.5),7,3,64)
print('RADIAL CONNECTED ASSERTIONS PASSED')
