"""Idempotent: give each go-fig figure an anchor (fig-X-Y) and add it to list-of-figures.html."""
import re,glob,html,os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
lof=open('list-of-figures.html').read();added=0
for f in glob.glob('chapters/*/index.html'):
    s=open(f).read()
    if 'id="go-fig"' not in s: continue
    d=f.split('/')[1]
    for m in re.finditer(r'<figure id="go-fig">.*?<figcaption><b>Figure ([\w.]+)</b>(.*?)<span class="fsrc">',s,re.S):
        num,cap=m.group(1),m.group(2);aid='fig-'+num.replace('.','-').lower()
        if f'id="{aid}"' not in s: s=s.replace(m.group(0),f'<a id="{aid}"></a>'+m.group(0),1)
        if f'#{aid}"' in lof: continue
        txt=html.unescape(re.sub('<[^>]+>','',cap).replace('&nbsp;',' ')).strip()
        txt=html.escape(txt) if len(txt)<=220 else html.escape(txt[:217].rsplit(' ',1)[0])+'&hellip;'
        h=lof.find(f'<h2><a href="chapters/{d}/">');e=lof.find('</ul>',h)
        lof=lof[:e]+f'<li><a href="chapters/{d}/#{aid}"><span class="n">Figure {num}</span></a>{txt}</li>'+lof[e:];added+=1
    open(f,'w').write(s)
if added:
    m=re.search(r'([\d,]+) figures in',lof);lof=lof.replace(m.group(0),f"{int(m.group(1).replace(',',''))+added:,} figures in",1)
open('list-of-figures.html','w').write(lof);print('lof added',added)
