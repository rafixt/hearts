#!/usr/bin/env python3
"""Heart 30 Languages — Termux: beating heart, I love you in many languages.
Run: python heart_30_languages.py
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

WORDS=["I love you","Bhalobashi","Te amo","Je t'aime","Ich liebe dich","Ti amo","Saranghae","Aishiteru",
"Wo ai ni","Main tumse pyar karta hoon","Seni seviyorum","Eu te amo","Ik hou van je","Kocham cie",
"Miluji te","Szeretlek","Te iubesc","Volim te","Sagapo","Mahal kita","Aku cinta kamu","Saya sayang awak",
"Chan rak khun","Anh yeu em","Nakupenda","Ke a go rata","Ndinokuda","Mo ni fe","Uthanda wena","Jag alskar dig"]
rng=random.Random(29)
pts=[]
for i in range(2600):
    a=rng.uniform(0,6.283); r=rng.random()**0.5
    pts.append((16*math.sin(a)**3*r,(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))*r))
def draw(put,W,H,t):
    cx,cy=W/2,H*0.42; S=min(W/36,H/18)
    beat=1+0.07*max(0,math.sin(t*4))**3
    for x,y in pts: put(cx+x*S*beat,cy-y*S*0.55*beat,"●",(255,85,140))
    idx=int(t//0.9)%len(WORDS); txt=WORDS[idx]
    for i,ch in enumerate(txt): put(int(cx-len(txt)/2)+i,H*0.82,ch,(255,225,235))
    num=f"{idx+1} / 30"
    for i,ch in enumerate(num): put(int(cx-len(num)/2)+i,H*0.88,ch,(210,180,200))
if __name__=="__main__": run(draw)
