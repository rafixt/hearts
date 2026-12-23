#!/usr/bin/env python3
"""Love Languages — Termux: a heart filled with love words from many languages.
Run: python love_languages.py"""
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

WORDS=["love","amour","amor","liebe","sarang","ai","prem","bhalobasha","mahal","sayang",
"rakkaus","ask","milo","liefde","dragoste","szerelem","karlek","kjærlighet","muhabbat","hubb"]
rng=random.Random(18)
def inside(x,y):
    return (x/16)**2+((y-2)/15)**2<1 and not (y>9 and abs(x)<(y-9)*1.4)
def draw(put,W,H,t):
    cx,cy=W/2,H/2; S=min(W/38,H/19)
    pulse=1+0.04*math.sin(t*2.6)
    # filled heart dots
    for gy in range(-17,18):
        for gx in range(-17,18):
            x,y=gx/16,(gy-3)/16
            if (x*x+y*y-1)**3-x*x*y**3<0:
                put(cx+gx*S*pulse,cy-gy*S*0.55*pulse,"●",(255,105,160))
    # words inside
    rows=[(-8,3),(-5,6),(-2,8),(1,9),(4,7),(7,4)]
    for j,(yy,half) in enumerate(rows):
        w=WORDS[(j+int(t//2))%len(WORDS)]
        for i,ch in enumerate(w):
            put(int(cx-len(w)/2)+i,cy-yy*S*0.55,ch,(255,245,250))
if __name__=="__main__": run(draw)
