"""Genera vistas ortogonales sintéticas de control en un directorio nuevo."""
import struct
import zlib
from pathlib import Path
import sys

def chunk(tag, data):
    return (struct.pack(">I", len(data)) + tag + data
            + struct.pack(">I", zlib.crc32(tag + data)))

def view(width, height, scale):
    rows = bytearray()
    for y in range(240):
        rows.append(0)
        for x in range(400):
            color = 'eef1f4'
            if 40 <= x < 40 + width and 30 <= y < 30 + height:
                color = '24608b'
                if (x-75)**2 + (y-60)**2 < 14**2:
                    color = 'eef1f4'
            if scale and 40 <= x < 140 and 200 <= y < 212:
                color = 'de5621'
            rows.extend(bytes.fromhex(color))
    header = struct.pack(">IIBBBBB",400,240,8,2,0,0,0)
    return (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', header)
            + chunk(b'IDAT', zlib.compress(rows)) + chunk(b'IEND', b''))

if __name__ == '__main__':
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=False)
    for name, args in [('frente',(300,150,True)), ('superior',(250,70,True)),
                       ('sin-escala',(210,110,False))]:
        (out / (name + '.png')).write_bytes(view(*args))

