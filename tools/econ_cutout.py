import sys, os
from collections import deque
from PIL import Image, ImageFilter
def cutout(path, box, seeds, edges="tlrb", dark=95):
    im = Image.open(path).convert("RGB").crop(box)
    w, h = im.size; px = im.load()
    def isdark(x, y):
        r, g, b = px[x, y]; return (0.3*r + 0.59*g + 0.11*b) < dark
    bg = bytearray(w*h); q = deque()
    def push(x, y):
        i = y*w+x
        if not bg[i] and not isdark(x, y): bg[i] = 1; q.append((x, y))
    for x in range(w):
        if 't' in edges: push(x, 0)
        if 'b' in edges: push(x, h-1)
    for y in range(h):
        if 'l' in edges: push(0, y)
        if 'r' in edges: push(w-1, y)
    while q:
        x, y = q.popleft()
        for nx, ny in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if 0 <= nx < w and 0 <= ny < h: push(nx, ny)
    # keep only components (non-bg) touching seeds
    keep = bytearray(w*h); q = deque()
    for sx, sy in seeds:
        sx -= box[0]; sy -= box[1]; i = sy*w+sx
        if not bg[i] and not keep[i]: keep[i] = 1; q.append((sx, sy))
    while q:
        x, y = q.popleft()
        for nx, ny in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if 0 <= nx < w and 0 <= ny < h:
                i = ny*w+nx
                if not bg[i] and not keep[i]: keep[i] = 1; q.append((nx, ny))
    m = Image.new("L", (w, h)); m.putdata([255 if k else 0 for k in keep])
    m = m.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(0.8))
    out = im.convert("RGBA"); out.putalpha(m)
    bb = m.getbbox(); return out.crop(bb) if bb else out
