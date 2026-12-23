#!/usr/bin/env python3
"""Love Letter — Termux: an envelope opens, LOVE YOU words fly out.
Run: python love_letter.py
"""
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

rng=random.Random(22)
words=[(rng.random(),rng.random()) for _ in range(24)]
def draw(put,W,H,t):
    cx,cy=W/2,H*0.58; ew,eh=int(W*0.62),int(H*0.30)
    x0,y0=int(cx-ew/2),int(cy-eh/2)
    ph=(t%7)/7; open_amt=min(1,ph*2)
    for wx,wy in words:
        y=cy-((wy+t*0.07)%0.5)*H; x=cx+(wx-0.5)*W*0.8+math.sin(t+wy*9)*2
        put(x,y,"♥",(255,130,175))
    for dy in range(eh):
        for dx in range(ew):
            put(x0+dx,y0+dy,"█",(245,238,228))
    for i in range(ew):
        u=i/ew
        put(x0+i,y0+int(abs(u-0.5)*eh*0.9),"╲" if u<0.5 else "╱",(215,195,175))
        put(x0+i,y0+eh-1-int(abs(u-0.5)*eh*0.7),"╱" if u<0.5 else "╲",(225,205,185))
    flap=int(eh*0.55*open_amt)
    for i in range(ew):
        u=i/ew
        put(x0+i,y0-flap+int(abs(u-0.5)*flap),"─",(255,250,242))
    msg="LOVE YOU"; beat=1+0.15*math.sin(t*5)
    for i,ch in enumerate(msg): put(int(cx-len(msg)/2)+i,cy-2,ch,(235,60,110))
    put(cx,cy+1,"♥",(235,60,110))
if __name__=="__main__": run(draw)
