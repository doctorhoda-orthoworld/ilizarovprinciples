#!/usr/bin/env python3
"""Re-apply the animated avatar after a site rebuild: adds one <script> tag to every page with img.av,
removes the older per-page avatar edits. Safe to run repeatedly."""
import glob,re,os
n=0
for f in glob.glob('**/*.html',recursive=True):
    s=open(f).read()
    if 'class="av' not in s: continue
    depth=f.count('/'); rel='../'*depth
    s2=re.sub(r'<script defer src="[^"]*avatar/sfx\.js"></script>\n?','',s)
    if 'avatar/avatar.js' not in s2:
        s2=s2.replace('</body>',f'<script defer src="{rel}avatar/avatar.js"></script>\n</body>',1)
    if s2!=s: open(f,'w').write(s2); n+=1
print('pages updated:',n)
