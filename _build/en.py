# en.html is index.html: tas pats puslapis, angliski tekstai jau HTML'e. Paleisti po kiekvieno pradinio puslapio keitimo: python _build/en.py
import re,json,html
from pathlib import Path
R=Path(__file__).resolve().parent.parent
s=(R/'index.html').read_text(encoding='utf-8')
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
esc=lambda t:html.escape(html.unescape(t),quote=True)
lt_t=re.search(r'<title>(.*?)</title>',s)[1];lt_d=re.search(r'<meta name="description" content="([^"]*)"',s)[1]
m=re.search(r'en: \{ title: "([^"]*)", desc: "([^"]*)" \}',s);T,D=m[1],m[2]
# META.lt be document.title, kitaip perjungus i LT liktu angliska antraste
s,k=re.subn(r"lt: \{ title: document\.title,\s*desc: \(document\.querySelector\('meta\[name=description\]'\)\|\|\{\}\)\.content \|\| '' \}",lambda _:'lt: { title: %s, desc: %s }'%(json.dumps(html.unescape(lt_t),ensure_ascii=False),json.dumps(html.unescape(lt_d),ensure_ascii=False)),s);assert k==1,k
r('<html lang="lt">','<html lang="en">');r(f'<title>{lt_t}</title>',f'<title>{T}</title>')
s=re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*',lambda m:m[1]+esc(D),s);s=re.sub(r'(<meta property="og:title" content=")[^"]*',lambda m:m[1]+esc(T),s)
r('<meta property="og:url" content="https://karylo.lt/">','<meta property="og:url" content="https://karylo.lt/en">');r('content="lt_LT"','content="en_GB"');r('<link rel="canonical" href="https://karylo.lt/">','<link rel="canonical" href="https://karylo.lt/en">')
r('Karylo kuria svetaines, el. parduotuves ir verslo procesų automatizacijas. Kaina sutariama prieš pradedant.','Karylo builds websites, online shops and business automation. The price is agreed before we start.')
# DUK schema anglu kalba, is to paties HTML
qa=re.findall(r'<button class="faq-q"[^>]*><span data-en="([^"]*)">.*?<div class="faq-a-inner" data-en="([^"]*)"',s,re.S)
i=s.index('"@type": "FAQPage"');i=s.rindex('>',0,i)+1;j=s.index('</script>',i);d=json.loads(s[i:j]);assert len(qa)==len(d['mainEntity'])
for x,(q,a) in zip(d['mainEntity'],qa):x['name']=html.unescape(q);x['acceptedAnswer']['text']=html.unescape(a)
s=s[:i]+'\n'+json.dumps(d,ensure_ascii=False,indent=2)+'\n'+s[j:]
AR={'Karylo — pradžia':'Karylo home','Pagrindinis meniu':'Main menu','Meniu':'Menu','Mobilus meniu':'Mobile menu','Uždaryti':'Close','Ankstesnis':'Previous','Kitas':'Next','Poraštė':'Footer','Siųsti':'Send','Žinutė':'Message','Kuo galime padėti?':'How can we help?'}
n=0
def body(t):
    global n
    def f(m):
        global n
        a,en,x=m[2],m[3],m[4]
        if 'data-lt=' in a or not x.strip():return m[0]
        n+=1;p=('1' if x[0].isspace() else '0')+('1' if x[-1].isspace() else '0')
        L=x[:len(x)-len(x.lstrip())];E=x[len(x.rstrip()):]
        return f'<{m[1]}{a} data-lt="{esc(x.strip())}"'+(f' data-pad="{p}"' if p!='00' else '')+f'>{L}{en}{E}</{m[1]}>'
    t=re.sub(r'<(\w+)([^>]*?\sdata-en="([^"]*)"[^>]*)>([^<]*)</\1>',f,t)
    t=re.sub(r'aria-label="([^"]*)" data-en-label="([^"]*)"',r'aria-label="\2" data-lt-label="\1" data-en-label="\2"',t)
    t=re.sub(r'placeholder="([^"]*)" data-ph-en="([^"]*)"',r'placeholder="\2" data-ph-lt="\1" data-ph-en="\2"',t)
    return re.sub(r'aria-label="([^"]*)"(?! data-lt-label)',lambda m:f'aria-label="{AR.get(m[1],m[1])}"',t)
parts=re.split(r'(<(?:script|style)\b.*?</(?:script|style)>)',s,flags=re.S);s=''.join(x if i%2 else body(x) for i,x in enumerate(parts))
r('<a href="/en" hreflang="en">English</a>','''<a href="/" hreflang="lt" onclick="try{localStorage.setItem('karylo-lang','lt')}catch(e){}">Lietuviškai</a>''')
r('<a href="/" class="brand"','<a href="/en" class="brand"',2);r('<a class="m-link" href="/"','<a class="m-link" href="/en"')
(R/'en.html').write_text(s,encoding='utf-8',newline='\n')
b=re.sub(r'<(script|style)\b.*?</\1>','',s,flags=re.S)
print('isversta',n,'| liko LT aria:',sorted({x for x in re.findall(r'aria-label="([^"]*)"',b) if re.search('[ąčęėįšųūž]',x,re.I)}))
print('liko LT tekstas:',sorted({x.strip()[:60] for x in re.findall(r'>([^<]+)<',b) if re.search('[ąčęėįšųūž]',x,re.I)}))
