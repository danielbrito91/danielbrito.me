"""Confere _site: links internos, âncoras, URLs antigas e resposta dos links externos."""
import re,sys,html,pathlib,subprocess
from concurrent.futures import ThreadPoolExecutor
R=pathlib.Path('_site');bad=[];ext=set()
BASE='/danielbrito.me'  # baseurl provisório; '' quando o domínio próprio entrar
for u in ['index.html','blog/index.html','about-me/index.html','datasets-de-tts-em-portugues/index.html','feed.xml','sitemap.xml']:
    print('existe' if (R/u).exists() else 'AUSENTE',u)
for f in R.rglob('*.html'):
    s=f.read_text()
    for l in map(html.unescape,re.findall(r'(?:href|src)="([^"]+)"',s)):
        l=l.replace('https://danielbrito91.github.io','').replace('https://danielbrito.me','') or '/'
        if l.startswith('/'):
            if BASE and not l.startswith(BASE): bad.append((str(f),'sem baseurl: '+l));continue
            l=l[len(BASE):] or '/'
        if l.startswith('http'): ext.add(l);continue
        if l.startswith('mailto:'): continue
        p,_,a=l.partition('#')
        t=f if not p else R/p.lstrip('/')
        if t.is_dir(): t/='index.html'
        if not t.exists() or (a and f'id="{a}"' not in t.read_text()): bad.append((str(f),l))
print('internos quebrados:',bad)
def c(u):
    r=subprocess.run(['curl','-skL','-m','20','-r','0-0','-A','Mozilla/5.0','-o','/dev/null','-w','%{http_code}',u],capture_output=True,text=True).stdout
    return r,u
if '--local' not in sys.argv:
    with ThreadPoolExecutor(12) as x:
        for r,u in sorted(x.map(c,ext)):
            if r not in('200','206'): print('externo',r,u)
    print('externos testados:',len(ext))
sys.exit(bool(bad))
