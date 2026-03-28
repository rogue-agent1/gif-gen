#!/usr/bin/env python3
"""Minimal GIF89a generator (animated)."""
import sys,struct
def write_gif(filename,frames,width,height,delay=10):
    palette=[]
    for i in range(256):
        palette.extend([i,0,255-i])  # gradient palette
    with open(filename,'wb') as f:
        # Header
        f.write(b'GIF89a')
        f.write(struct.pack('<HH',width,height))
        f.write(bytes([0xf7,0,0]))  # GCT flag, 256 colors
        f.write(bytes(palette))
        # Netscape extension for looping
        f.write(b'\x21\xff\x0bNETSCAPE2.0\x03\x01\x00\x00\x00')
        for frame in frames:
            # GCE
            f.write(b'\x21\xf9\x04\x00')
            f.write(struct.pack('<H',delay))
            f.write(b'\x00\x00')
            # Image descriptor
            f.write(b'\x2c')
            f.write(struct.pack('<HHHH',0,0,width,height))
            f.write(b'\x00')
            # LZW minimum code size
            min_code=8;f.write(bytes([min_code]))
            # Simple uncompressed sub-blocks
            data=bytes(frame)
            i=0
            while i<len(data):
                chunk=data[i:i+254]
                f.write(bytes([len(chunk)+1,min_code+1]));f.write(chunk)
                i+=254
            f.write(b'\x00')
        f.write(b'\x3b')
def main():
    w,h=32,32;frames=[]
    for t in range(10):
        frame=[]
        for y in range(h):
            for x in range(w):
                frame.append((x*8+t*25)%256)
        frames.append(frame)
    write_gif("/tmp/anim.gif",frames,w,h,delay=20)
    print(f"Generated /tmp/anim.gif ({w}x{h}, {len(frames)} frames)")
if __name__=="__main__": main()
