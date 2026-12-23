#!/usr/bin/env python3
"""Heartbreak — Termux: a heart of words cracks and falls apart.
Run: python heartbreak.py"""
import argparse, math, random, shutil, sys, time

def sig(out):
    if not out.isatty(): return
    c,r=shutil.get_terminal_size((80,24))
    for i,l in enumerate(["╭──────────╮","│  RAFIxT  │","╰──────────╯"]):
        out.write(f"\033[{r-2+i};{max(1,c-12)}H{l}")
def run(draw):
    ap=argparse.ArgumentParser(); ap.add_argument("--frames",type=int,default=0); a=ap.parse_args()
    out=sys.stdout; f=0
    try:
        out.write("\033[?1049h\033[?25l")
        while True:
            cols,rows=shutil.get_terminal_size((80,24)); W,H=max(30,cols-2),max(18,rows-2)
            g=[[" "]*W for _ in range(H)]; c=[[None]*W for _ in range(H)]
            def put(x,y,ch,col):
                xi,yi=int(round(x)),int(round(y))
                if 0<=xi<W and 0<=yi<H: g[yi][xi]=ch; c[yi][xi]=col
            draw(put,W,H,f/24)
            px,py=max(0,(cols-W)//2),max(0,(rows-H)//2)
            buf=["\033[H"+"\n"*py]
            for yi in range(H):
                line=[" "*px]; last=None
                for xi in range(W):
                    col=c[yi][xi]
                    if col!=last: line.append("\033[0m" if col is None else f"\033[38;2;{col[0]};{col[1]};{col[2]}m"); last=col
                    line.append(g[yi][xi])
                line.append("\033[0m\033[K"); buf.append("".join(line))
            out.write("\n".join(buf)+"\033[J"); sig(out); out.flush()
            f+=1
            if a.frames and f>=a.frames: break
            time.sleep(1/24)
    except KeyboardInterrupt: pass
    finally: out.write("\033[0m\033[?25h\033[?1049l"); out.flush()

rng=random.Random(7)
pts=[]
for i in range(900):
    a=rng.uniform(0,6.283); r=rng.random()**0.5
    x=16*math.sin(a)**3*r; y=(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))*r
    pts.append((x,y,rng.uniform(0.5,1.5)))
def draw(put,W,H,t):
    cx,cy=W/2,H*0.44; S=min(W/36,H/18); ph=(t%9)/9
    crack=max(0,(ph-0.35)/0.65)
    for x,y,sp in pts:
        side=1 if x>0 else -1
        dx=side*crack*crack*7*sp; dy=crack*crack*H*0.35*sp
        col=(255,int(90+80*(1-crack)),int(130+60*(1-crack)))
        put(cx+x*S+dx,cy-y*S*0.55+dy,"●",col)
    if crack>0:
        for j in range(14):
            put(cx+math.sin(j*1.3)*1.2,cy-6+j,"╱",(255,240,240))
if __name__=="__main__": run(draw)
