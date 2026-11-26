import sys,re,html
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s): super().__init__(); s.skip=0; s.t=[]; s.h=[]; s.cur=None
    def handle_starttag(s,tag,a):
        if tag in("script","style","noscript","svg"): s.skip+=1
        if tag in("h1","h2","h3"): s.cur=tag; s.h.append([tag,""])
    def handle_endtag(s,tag):
        if tag in("script","style","noscript","svg") and s.skip: s.skip-=1
        if tag in("h1","h2","h3"): s.cur=None
    def handle_data(s,d):
        if s.skip: return
        s.t.append(d)
        if s.cur and s.h: s.h[-1][1]+=d
for path in sys.argv[1:]:
    p=P(); p.feed(open(path,encoding="utf-8",errors="ignore").read())
    txt=re.sub(r"\s+"," "," ".join(p.t)); low=txt.lower()
    stock=["elevate","seamless","unlock","empower","leverage","revolutionis","revolutioniz","game-changer","game changer","cutting-edge","robust","delve","tapestry","journey","supercharge","transform your"]
    hits={w:low.count(w) for w in stock if low.count(w)}
    nx=len(re.findall(r"\bnot (just|only)\b|\bisn't just\b|\bit's not\b|\byou do not have an?\b|\byou don't have an?\b",low))
    emoji=len(re.findall("[\U0001F300-\U0001FAFF✨✅⭐]",txt))
    heads=[(t,re.sub(r"\s+"," ",x).strip()) for t,x in p.h if x.strip()]
    frag=sum(1 for t,x in heads if x.endswith(".") and len(x.split())<=7)
    print(f"== {path}: {len(txt.split())} words | em-dash {txt.count(chr(8212))} | stock {hits} | not-X-but-Y {nx} | emoji {emoji} | short headings ending '.' {frag}/{len(heads)}")
    for t,x in heads[:14]: print("   ",t,x[:90])
