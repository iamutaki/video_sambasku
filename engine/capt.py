"""Karaoke captions rendered as an overlay pass. Word timing: Whisper word times (WORK/asr.json from transcribe.py)
matched to the script; without asr.json, an estimate from the script + the narration's pauses.
Placement and width come from layout.py (social safe zone, caption band).
usage: python3 capt.py SCRIPT.txt BASE.mp4 OUT.mp4 [t0 t1]   (t0/t1 = optional preview window in seconds)"""
import sys, re, json, math, subprocess, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import config as C
import glyphs
import layout as LY
SP=C.WORK
W,H=1080,1920; FPS=C.FPS
FD=C.FD
YEL=(255,214,10); WHITE=(255,255,255)
PILL_Y=LY.CAPTION_Y; STRIP_Y,STRIP_H=PILL_Y-100,200     # pill sits in the caption band of layout.py
CSZ,PH,PADX=50,100,36
MAXW=2*(LY.BTN_RIGHT-LY.CX)-2*PADX            # centred pill must clear the right button column
def syl(w):
    w=re.sub(r'[^a-zA-Z]','',w.lower())
    n=len(re.findall(r'[aiueo]+',w)); return max(1,n)
def load_words(text):
    toks=re.findall(r"\S+",text.replace('\n',' '))
    return [dict(w=t,syl=syl(t),brk=(t[-1] in '.,;:!?'),end=(t[-1] in '.!?')) for t in toks]
def speech_segments(pauses,dur):
    segs=[]; t=0.0
    for a,b in pauses:
        if a-t>0.05: segs.append((t,a))
        t=b
    if dur-t>0.05: segs.append((t,dur))
    return segs
def align(words,segs):
    N=len(words); S=len(segs); cs=np.concatenate([[0],np.cumsum([w['syl'] for w in words])])
    tot=cs[-1]; rate=tot/sum(b-a for a,b in segs)
    INF=1e18
    # dp[s][i]: best cost placing first i words into first s segments
    dp=np.full((S+1,N+1),INF); bk=np.zeros((S+1,N+1),int); dp[0][0]=0
    for s in range(1,S+1):
        d=segs[s-1][1]-segs[s-1][0]; exp_=rate*d
        for i in range(0,N+1):
            best=INF; arg=0
            for j in range(0,i+1):
                if dp[s-1][j]>=INF: continue
                k=cs[i]-cs[j]
                cost=(k-exp_)**2/(exp_+1.5)
                if i>j and i<N and not words[i-1]['brk']: cost+=5.0       # prefer cutting after punctuation
                if i>j and i<N and words[i-1]['end']: cost-=1.5
                if i==j: cost+=3.0                                         # empty segment is unlikely
                c=dp[s-1][j]+cost
                if c<best: best=c; arg=j
            dp[s][i]=best; bk[s][i]=arg
    cuts=[N]; i=N
    for s in range(S,0,-1): i=bk[s][i]; cuts.append(i)
    cuts=cuts[::-1]   # cuts[s]..cuts[s+1] words belong to segment s
    out=[]
    for s,(a,b) in enumerate(segs):
        ws=words[cuts[s]:cuts[s+1]]
        if not ws: continue
        wt=[w['syl']+0.35 for w in ws]; tt=sum(wt); t=a
        for w,x in zip(ws,wt):
            d=(b-a)*x/tt; out.append(dict(w=w['w'],t0=t,t1=t+d,seg=s)); t+=d
    return out
def norm(w): return re.sub(r'[^a-z0-9]','',w.lower())
def align_asr(words,asr,segs):
    """script words -> times from Whisper words (asr.json): matched words take Whisper's times, runs Whisper misheard
    are spread by syllables between their matched neighbours"""
    import difflib
    m=[]
    for x in asr:                                       # Whisper splits reduplication: 'tempat' + '-tempatnya'
        if m and x['w'].startswith('-'): m[-1]=dict(w=m[-1]['w']+x['w'],t0=m[-1]['t0'],t1=x['t1'])
        else: m.append(dict(x))
    asr=m
    a=[norm(w['w']) for w in words]; b=[norm(x['w']) for x in asr]
    t0=[None]*len(words); t1=[None]*len(words)
    for blk in difflib.SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks():
        for k in range(blk.size): t0[blk.a+k]=asr[blk.b+k]['t0']; t1[blk.a+k]=asr[blk.b+k]['t1']
    hit=sum(x is not None for x in t0)
    start=segs[0][0] if segs else 0.0; end=segs[-1][1] if segs else asr[-1]['t1']
    i=0; N=len(words)
    while i<N:
        if t0[i] is not None: i+=1; continue
        j=i
        while j<N and t0[j] is None: j+=1
        lo=t1[i-1] if i>0 else start; hi=t0[j] if j<N else end
        wt=[words[k]['syl']+0.35 for k in range(i,j)]; tt=sum(wt); t=lo
        for k,x in zip(range(i,j),wt):
            d=max(0.0,hi-lo)*x/tt; t0[k]=t; t1[k]=t+d; t+=d
        i=j
    seg_of=lambda t: next((k for k,(x,y) in enumerate(segs) if x-0.15<=t<=y+0.15),-1)
    print('asr match %d/%d script words'%(hit,N))
    return [dict(w=w['w'],t0=t0[k],t1=max(t1[k],t0[k]+0.05),seg=seg_of(t0[k])) for k,w in enumerate(words)]
def chunks(timed,maxw=MAXW,maxn=4):
    f=glyphs.load(FD+'Bold.ttf',CSZ); res=[]; cur=[]
    def flush():
        nonlocal cur
        if cur: res.append(cur); cur=[]
    for k,w in enumerate(timed):
        if cur:
            gap=w['t0']-cur[-1]['t1']; width=f.getlength(' '.join(x['w'] for x in cur+[w]))
            if gap>0.3 or width>maxw or len(cur)>=maxn or cur[-1]['w'][-1] in '.!?,;:' : flush()
        cur.append(w)
    flush()
    # avoid orphan one-word chunks inside a phrase by merging with neighbour when short
    return res
_font=glyphs.load(FD+'Bold.ttf',CSZ)
def draw_chunk(ch,t,alpha=1.0,pop=1.0):
    words=[x['w'] for x in ch]; sp=_font.getlength(' ')
    ws=[_font.getlength(w) for w in words]; tw_=sum(ws)+sp*(len(ws)-1)
    pw=int(tw_+2*PADX); ph=PH
    S=2; L=Image.new('RGBA',(pw*S,ph*S),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.rounded_rectangle((0,0,pw*S-1,ph*S-1),radius=int(ph*S*0.34),fill=(8,14,40,222),outline=(255,214,10,110),width=2*S)
    L=L.resize((pw,ph),Image.LANCZOS); d=ImageDraw.Draw(L)
    x=PADX
    for k,(w,wd) in enumerate(zip(words,ws)):
        cur=ch[k]['t0']<=t<ch[k]['t1']+0.02
        col=YEL if cur else WHITE
        d.text((x,ph//2+2),w,font=_font,fill=col,anchor='lm'); x+=wd+sp
    if pop<1:
        s=0.88+0.12*pop; L=L.resize((max(1,int(pw*s)),max(1,int(ph*s))),Image.BILINEAR)
    if alpha<1:
        a=L.getchannel('A').point(lambda v:int(v*alpha)); L.putalpha(a)
    return L
try: NOCAP=json.load(open(SP+'timing.json')).get('nocap',[])   # speech-bubble lines (render_video.py): no caption
except Exception: NOCAP=[]
def caption_frame(chs,t):
    strip=Image.new('RGBA',(W,STRIP_H),(0,0,0,0))
    if any(a<=t<=b for a,b in NOCAP): return strip
    cur=None
    for k,ch in enumerate(chs):
        nxt=chs[k+1][0]['t0'] if k+1<len(chs) else 1e9
        a=ch[0]['t0']-0.04; b=min(ch[-1]['t1']+0.18,nxt-0.01 if nxt-ch[-1]['t1']<0.5 else 1e9)
        if a<=t<b: cur=(ch,a,b); break
    if cur:
        ch,a,b=cur; pop=min(1,(t-a)/0.12); al=min(1,(b-t)/0.1,(t-a)/0.06+0.2)
        L=draw_chunk(ch,t,min(1,al),pop**0.6)
        strip.alpha_composite(L,(W//2-L.width//2,PILL_Y-STRIP_Y-L.height//2))
    return strip
def main():
    script,base,out=sys.argv[1:4]; t0=float(sys.argv[4]) if len(sys.argv)>4 else 0.0; t1=float(sys.argv[5]) if len(sys.argv)>5 else None
    pauses=json.load(open(SP+'pauses.json')); dur=C.duration(base)
    words=load_words(open(script).read()); segs=speech_segments(pauses,dur)
    asr=SP+'asr.json'                                   # Whisper word times (transcribe.py), else pause-based estimate
    timed=align_asr(words,json.load(open(asr)),segs) if os.path.exists(asr) else align(words,segs)
    json.dump(timed,open(SP+'words.json','w'),ensure_ascii=False)
    chs=chunks(timed)
    t1=t1 or dur; n0=int(t0*FPS); n1=int(t1*FPS)
    cmd=['ffmpeg','-v','error','-y','-ss',f'{t0:.3f}','-i',base,'-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{STRIP_H}','-r',str(FPS),'-i','-',
         '-filter_complex',f'[0:v][1:v]overlay=0:{STRIP_Y}:format=auto[v]','-map','[v]','-map','0:a?','-t',f'{t1-t0:.3f}','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-r',str(FPS),
         '-c:a','copy','-movflags','+faststart',out+'.tmp.mp4']   # keep the base video's narration + music
    p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    for fi in range(n0,n1): p.stdin.write(np.asarray(caption_frame(chs,fi/FPS)).tobytes())
    p.stdin.close(); rc=p.wait()
    if rc==0: os.replace(out+'.tmp.mp4',out)
    print('rc',rc,'chunks',len(chs),'words',len(timed))
    if rc==0 and t0==0 and len(sys.argv)<=5: subprocess.run([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'qa.py'),out])
if __name__=='__main__': main()
