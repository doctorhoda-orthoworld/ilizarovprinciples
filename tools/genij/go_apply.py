import re,sys,html,go_refs,go_content
ROOT='/home/claude/ilizarovprinciples/chapters/'
GEN="These additions come from a complete reading of the Kurgan journal <i>Genij Ortopedii</i> (1995–2026); findings are given in the author's own words, with the original papers cited."
log=[]
for d,c in go_content.C.items():
    f=ROOT+d+'/index.html'; s=open(f).read()
    if 'id="go-kurgan"' in s: log.append((d,'skip')); continue
    i=s.rfind('<ol class="refs">'); j=s.find('</ol>',i)
    existing=s[i:j].count('<li>')
    keys=[]
    for it in c['items']:
        for k in re.findall(r'\[\[(\w+)\]\]',it):
            if k not in keys: keys.append(k)
    num={}; newrefs=[]; n=existing
    for k in keys:
        r=go_refs.R[k]; m=re.search(r'(doi:\S+|view/\d+)',r)
        if m and m.group(1).rstrip('.') in s[i:j]:
            # already listed: find its number
            lis=s[i:j].split('<li>')[1:]
            num[k]=[x for x,li in enumerate(lis,1) if m.group(1).rstrip('.') in li][0]; continue
        n+=1; num[k]=n; newrefs.append(r)
    def sub(t): return re.sub(r'\[\[(\w+)\]\]',lambda m:'[%d]'%num[m.group(1)],t)
    body='<h3 id="go-kurgan">Evidence from the Kurgan journal <i>Genij Ortopedii</i></h3>\n'
    body+='<p>'+(c['intro']+' ' if c['intro'] else '')+GEN+'</p>\n<ul>'+''.join('<li>'+sub(x)+'</li>' for x in c['items'])+'</ul>\n'
    if c.get('box'): body+='<aside class="box teal"><h4>%s</h4><p>%s</p></aside>\n'%c['box']
    body+='<p>Change, 23 December 2026. Evidence from the Kurgan journal <i>Genij Ortopedii</i> added (%d new references).</p>\n'%len(newrefs)
    # refs first (later in file)
    s=s[:j]+''.join('<li>'+html.escape(r,quote=False)+'</li>' for r in newrefs)+s[j:]
    e=s.find('<h2>Evidence Update</h2>')
    if e>0:
        end=s.find('</section>',e)
        cv=s.find('<p>Change in Version',e)
        pos=cv if 0<cv<end else end
        s=s[:pos]+body+s[pos:]
    else:
        rh=s.rfind('<h2>References'); sec=s.rfind('<section',0,rh)
        assert sec>0,d
        s=s[:sec]+'<section><h2>Evidence Update</h2>\n'+body+'</section>\n'+s[sec:]
    open(f,'w').write(s); log.append((d,len(c['items']),len(newrefs),existing))
for l in log: print(l)
