"""Cây DOM tối giản trên html.parser của thư viện chuẩn."""
from html.parser import HTMLParser
VOID={'br','img','input','meta','link','hr','source','wbr','area','col','embed','track'}
class N:
    def __init__(s,tag,attrs=None,parent=None): s.tag=tag;s.a=dict(attrs or {});s.c=[];s.p=parent
    def cls(s): return (s.a.get('class') or '').split()
    def walk(s):
        for k in s.c:
            if isinstance(k,N):
                yield k
                yield from k.walk()
    def all(s,tag=None,cls=None):
        return [n for n in s.walk() if (tag is None or n.tag==tag) and (cls is None or cls in n.cls())]
    def one(s,tag=None,cls=None):
        r=s.all(tag,cls); return r[0] if r else None
    def text(s):
        out=[]
        for k in s.c:
            if isinstance(k,str): out.append(k)
            elif k.tag not in ('rt','rp','script','style','svg'): out.append(k.text())
        return ''.join(out)
class P(HTMLParser):
    def __init__(s): super().__init__(); s.root=N('root'); s.cur=s.root
    def handle_starttag(s,t,a):
        if t in ('p','li','tr','td','th','dt','dd'):
            n=s.cur
            stop={'li':('ul','ol'),'tr':('table','tbody','thead'),'td':('tr',),'th':('tr',),'dt':('dl',),'dd':('dl',),'p':('div','section','li','td','body','main')}[t]
            same={'td':('td','th'),'th':('td','th'),'dt':('dt','dd'),'dd':('dt','dd')}.get(t,(t,))
            while n.p and n.tag not in stop:
                if n.tag in same: s.cur=n.p; break
                n=n.p
        n=N(t,a,s.cur); s.cur.c.append(n)
        if t not in VOID: s.cur=n
    def handle_startendtag(s,t,a): s.cur.c.append(N(t,a,s.cur))
    def handle_endtag(s,t):
        n=s.cur
        while n.p and n.tag!=t: n=n.p
        if n.p: s.cur=n.p
    def handle_data(s,d): s.cur.c.append(d)
def load(f):
    src=open(f,encoding='utf-8').read()
    # Sửa lỗi của trang gốc: onclick bị đóng bằng dấu nháy cong
    src=src.replace('&#8217;)&#8221;>', "')\">")
    p=P(); p.feed(src); return p.root
