#!/usr/bin/env python3
"""Independent Vaeltharyn Weave VW3 raster decoder (Pillow + NumPy).
Usage: python vw3_decode.py image.png [more-panels.png ...] [--out recovered_file]
Only visible RGB pixels are measured; no SVG paths, seed, sidecar or plaintext input.
"""
import argparse, json, math, struct, sys, zlib
from pathlib import Path
import numpy as np
from PIL import Image

N, C, TAU = 2000., 1000., 2*math.pi
RINGS = (6, 10, 16, 24, 32)
SHAPES = ("rose", "lotus", "compass", "hexagon", "diamond", "square", "triangle")
HEADER = 40
MAGIC = b"VW3!"
CRC = lambda b: zlib.crc32(b) & 0xffffffff

def bound(s,a):
    if s == 0: return .97-.045*np.cos(6*a)
    if s == 1: return .95-.075*np.cos(8*a)
    if s == 2: return .95-.087*np.cos(4*a)
    if s == 3: return .965*np.cos(np.pi/6)/np.cos((a+np.pi/6+4*TAU)%(np.pi/3)-np.pi/6)
    if s == 4: return .96/(np.abs(np.cos(a))**1.26+np.abs(np.sin(a))**1.26)**(1/1.26)
    if s == 5: return .93/(np.abs(np.cos(a))**5+np.abs(np.sin(a))**5)**(1/5)
    return .96*.5/np.cos((a+np.pi/3+4*TAU)%(TAU/3)-np.pi/3)

def cells(density):
    n=RINGS[density]; p=680/n
    out=[]
    for i in range(n):
        r=205+(i+.5)*p
        m=max(1,math.floor((TAU*r/8-p*.90)/(p*.91)))
        for sector in range(8):
            for j in range(m):
                a=sector*TAU/8+(j+.5)*TAU/(8*m)*.91+TAU/8*.045+(1 if i%2 else -1)*.009*TAU/8
                out.append((r,a,p))
    return np.asarray(out)

def candidate_points(density, shape):
    """For every glyph, eight-bit value = 16 * left nibble + right nibble.
    Array dimensions: glyph, side, nibble candidate, (x,y).
    """
    g=cells(density)
    r,a,p=(g[:,i,None,None] for i in range(3))
    n=np.arange(16)[None,None,:]; side=np.array([-1,1])[None,:,None]
    x=side*(.07+.082*(n//4)); y=-.25+.162*(n%4)
    rr=r+y*p; aa=a+x*p/r
    b=bound(shape,aa)
    return np.stack((rr*b*np.cos(aa),rr*b*np.sin(aa)),axis=-1)

def parse_packet(buf,density,shape):
    if len(buf)<40 or buf[:4]!=MAGIC or buf[4:6]!=bytes([density,shape]): raise ValueError("no VW3 header")
    flag=buf[6]
    idx,total,length,packed_len,checksum,size,piece_crc,head_crc=struct.unpack(">8I",buf[8:40])
    capacity=len(cells(density))-40
    if (flag>1 or not total or idx>=total or packed_len<1 or
        total!=(packed_len+capacity-1)//capacity or
        size!=min(capacity,packed_len-idx*capacity) or size>len(buf)-40 or CRC(buf[:36])!=head_crc):
        raise ValueError("invalid header CRC/length")
    data=buf[40:40+size]
    if CRC(data)!=piece_crc: raise ValueError("panel CRC mismatch")
    return dict(density=density,shape=shape,flag=flag,index=idx,total=total,length=length,
                packed_len=packed_len,crc=checksum,piece=data)

def locate(rgb):
    h,w=rgb.shape[:2]
    white=np.min(rgb,axis=2)>=249
    # Erode on four sides to distinguish the large white pearl from fine glints.
    rad=max(1,int(w*.0015))
    solid=np.zeros_like(white)
    if h>2*rad and w>2*rad:
        solid[rad:-rad,rad:-rad]=white[rad:-rad,rad:-rad]&white[:-2*rad,rad:-rad]&white[2*rad:,rad:-rad]&white[rad:-rad,:-2*rad]&white[rad:-rad,2*rad:]
    Y,X=np.nonzero(solid)
    X=X/w*N-C; Y=Y/h*N-C
    rr=np.hypot(X,Y); keep=(rr>420)&(rr<970)
    X,Y=X[keep],Y[keep]
    if not len(X): raise ValueError("orientation pearl not found; use full-size square original")
    k=np.floor((np.arctan2(Y,X)+np.pi)*360/TAU+.5).astype(int)%360
    bins=np.bincount(k,minlength=360)
    for i in np.argsort(-bins)[:12]:
        if bins[i]==0: continue
        good=(k==i)|(k==(i+1)%360)|(k==(i-1)%360)
        x,y=X[good].mean(),Y[good].mean()
        yield math.atan2(y,x),math.hypot(x,y)

def decode_image(path):
    rgb=np.asarray(Image.open(path).convert("RGB"))
    h,w=rgb.shape[:2]
    if abs(w/h-1)>.04: raise ValueError("supply one full square panel")
    if w>10000 or h>10000: raise ValueError("image exceeds 10,000 px safety limit")
    gray=np.asarray(Image.fromarray(rgb).convert("L"))
    cache={}
    for rot0,radius in locate(rgb):
        for s in range(len(SHAPES)):
            if abs(radius-925*bound(s,0))>14: continue
            for d in range(len(RINGS)):
                pts=cache.setdefault((d,s),candidate_points(d,s))
                for adjust in (0,.00015,-.00015,.00030,-.00030,.00045,-.00045,.00075,-.00075,.0011,-.0011,.0015,-.0015,.002,-.002,(-rot0 if abs(rot0)<.004 else 0)):
                    rot=rot0+adjust; co,si=math.cos(rot),math.sin(rot)
                    def sample(p):
                        px=C+p[...,0]*co-p[...,1]*si; py=C+p[...,0]*si+p[...,1]*co
                        scores=[]
                        for dx,dy in ((0,0),(-.38,0),(.38,0),(0,-.38),(0,.38)):
                            ix=np.clip(np.floor((px+dx)*w/N+.5).astype(int),0,w-1)
                            iy=np.clip(np.floor((py+dy)*h/N+.5).astype(int),0,h-1)
                            scores.append(gray[iy,ix])
                        q=np.maximum.reduce(scores).argmax(axis=-1)
                        return bytes((q[:,0]*16+q[:,1]).astype(np.uint8))
                    if sample(pts[:6])!=MAGIC+bytes([d,s]): continue
                    try: return parse_packet(sample(pts),d,s)
                    except ValueError: continue
    raise ValueError("no valid VW3 packet; source may have been resized, cropped or damaged")

def assemble(parts):
    if not parts: raise ValueError("no panels")
    p=parts[0]
    fields=("density","shape","flag","total","length","packed_len","crc")
    if any(any(x[f]!=p[f] for f in fields) for x in parts): raise ValueError("panels do not belong to one message")
    by_index={}
    for x in parts:
        if x["index"] in by_index and by_index[x["index"]]!=x["piece"]: raise ValueError("conflicting panel")
        by_index[x["index"]]=x["piece"]
    if len(by_index)!=p["total"]: raise ValueError(f"only {len(by_index)}/{p['total']} panels recovered")
    packed=b"".join(by_index[i] for i in range(p["total"]))
    if len(packed)!=p["packed_len"]: raise ValueError("invalid packed length")
    raw=zlib.decompress(packed) if p["flag"] else packed
    if len(raw)!=p["length"] or CRC(raw)!=p["crc"]: raise ValueError("envelope CRC mismatch")
    ml=struct.unpack(">I",raw[:4])[0]
    if ml>len(raw)-4: raise ValueError("invalid metadata length")
    return json.loads(raw[4:4+ml].decode("utf-8")),raw[4+ml:],p["crc"]

def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("images",nargs="+",help="full-resolution PNG image(s)")
    cli.add_argument("--out",help="save original recovered bytes to this file")
    a=cli.parse_args()
    parts=[]
    try:
        for img in a.images:
            p=decode_image(img); parts.append(p)
            print(f"{img}: panel {p['index']+1}/{p['total']} CRC verified",file=sys.stderr)
        meta,data,crc=assemble(parts)
        print(f"Verified envelope CRC32 {crc:08X}; {len(data)} original bytes; {meta}",file=sys.stderr)
        if a.out: Path(a.out).write_bytes(data)
        elif meta.get("kind")=="text" or meta.get("mime","").startswith("text/"):
            sys.stdout.buffer.write(data)
        else: print("Binary payload recovered; pass --out to save exact bytes.",file=sys.stderr)
    except (ValueError,OSError,zlib.error) as e:
        print(f"NOT DECODED: {e}",file=sys.stderr); return 1
    return 0

if __name__=="__main__": raise SystemExit(main())
