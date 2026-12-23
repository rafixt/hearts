#!/usr/bin/env python3
"""Two of Us — Termux: a tiny love story in four scenes.
Run: python two_of_us.py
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

SCENES=["Scene 1: The Cafe","Scene 2: The Rooftop","Scene 3: The Kitchen","Scene 4: Movie Night"]
rng=random.Random(26)
stars=[(rng.random(),rng.random()) for _ in range(70)]
def person(put,x,y,col):
    put(x,y-6,"●",(255,215,190))
    for dy in range(6):
        for dx in range(-2,3): put(x+dx,y-4+dy,"█",col)
    put(x-2,y+3,"│",col); put(x+2,y+3,"│",col)
def draw(put,W,H,t):
    idx=int(t//4)%4
    for sx,sy in stars: put(sx*W,sy*H*0.6,"·",(180,195,230))
    if idx==1:
        for dy in range(-3,4):
            for dx in range(-6,7):
                if (dx/6)**2+(dy/3)**2<1: put(W*0.8+dx,H*0.16+dy,"●",(245,240,220))
    base=H*0.72
    for x in range(W): put(x,base+4,"─",(120,130,160))
    person(put,W/2-7,base,(90,160,255)); person(put,W/2+7,base,(255,130,175))
    put(W/2,base-8+math.sin(t*3)*1,"♥",(255,80,130))
    if idx==0:
        for dx in range(-10,11): put(W/2+dx,base+1,"─",(200,160,120))
        put(W/2-4,base,"☕",(255,240,220)); put(W/2+4,base,"☕",(255,240,220))
    if idx==3:
        for dy in range(7):
            for dx in range(18): put(W/2-9+dx,H*0.18+dy,"█",(70,90,140))
        put(W/2,H*0.18+3,"♥",(255,150,190))
    txt=SCENES[idx]
    for i,ch in enumerate(txt): put(int(W/2-len(txt)/2)+i,H*0.88,ch,(235,238,248))
if __name__=="__main__": run(draw)
