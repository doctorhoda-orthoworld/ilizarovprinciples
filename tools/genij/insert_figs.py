import re,figs,go_refs
ROOT='/home/claude/ilizarovprinciples/chapters/'
for d,(fn,cap,keys) in figs.F.items():
    f=ROOT+d+'/index.html'; s=open(f).read()
    if 'id="go-fig"' in s: print('skip',d); continue
    ch=re.search(r'<figcaption><b>Figure ([0-9A-Za-z]+)\.',s)
    chn=ch.group(1) if ch else d.split('-')[0].lstrip('0').upper()
    nums=[int(x) for x in re.findall(r'<b>Figure %s\.(\d+)</b>'%re.escape(chn),s)]
    n=(max(nums) if nums else 0)+1
    i=s.rfind('<ol class="refs">'); j=s.find('</ol>',i); lis=s[i:j].split('<li>')[1:]
    cites=[]
    for k in keys:
        m=re.search(r'(doi:\S+|view/\d+)',go_refs.R[k]).group(1).rstrip('.')
        cites.append(str([x for x,li in enumerate(lis,1) if m in li][0]))
    fig=(f'<figure id="go-fig">{fn()}<figcaption><b>Figure {chn}.{n}</b> &nbsp;{cap} [{", ".join(cites)}]'
         f'<span class="fsrc">Original schematic, not to scale, drawn for this book from the cited <i>Genij Ortopedii</i> papers (Dec 2026).</span></figcaption></figure>\n')
    g=s.find('id="go-kurgan"'); u=s.find('</ul>',g)+len('</ul>')
    s=s[:u]+'\n'+fig+s[u:]
    open(f,'w').write(s); print(d,'Figure %s.%d'%(chn,n),cites)
