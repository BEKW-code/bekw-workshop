from pathlib import Path
import xml.etree.ElementTree as ET, re, zlib, math
def independent(svg):
    root=ET.fromstring(svg); ns={'s':'http://www.w3.org/2000/svg'}
    txt=' '.join(''.join(t.itertext()) for t in root.findall('.//s:text',ns))
    assert 'LOOK HERE' in txt and 'KETH’AR AND ZOÉ' in txt
    m=re.search(r'R=(\d+) C=(\d+) Y=([\d.]+) P=([\d.]+) A=([\d.]+).*?N=(\d+) CRC32=([0-9A-F]{8})',txt)
    r,c=map(int,m.group(1,2)); y,p,a=map(float,m.group(3,4,5)); n=int(m[6]); crc=int(m[7],16)
    lines=[]
    for path in root.findall('.//s:path',ns):
        t=path.attrib['d'].split()
        if len(t)!=3+7*c or t[0]!='M' or t[3]!='C':continue
        row=round((float(t[2])-y)/p)
        if 0<=row<r and abs(float(t[2])-(y+row*p))<.01:
            digits=[round((float(t[9+7*i])-y-row*p)/a+1.5) for i in range(c)]
            assert all(0<=i<=3 for i in digits)
            lines.append((row,digits))
    assert len(lines)==r
    ds=sum([d for _,d in sorted(lines)],[])
    raw=bytes(sum(ds[i+j]*4**(3-j) for j in range(4)) for i in range(0,4*n,4))
    assert zlib.crc32(raw)==crc
    return raw.decode()

if __name__ == "__main__":
    import sys
    if len(sys.argv) != 2: raise SystemExit("Usage: python weave-decode-v2.py artwork.svg")
    print(independent(Path(sys.argv[1]).read_text(encoding="utf-8")))
