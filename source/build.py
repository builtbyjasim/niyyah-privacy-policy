from pathlib import Path
from html import escape
import re, math
base=Path(__file__).resolve().parent
out=base.parent
out.mkdir(exist_ok=True)
def inline(s):
    s=escape(s.replace('terms-of-use.md','terms.html').replace('privacy-policy.md','index.html'))
    s=re.sub(r'\[(.*?)\]\((.*?)\)',r'<a href="\2">\1</a>',s)
    s=re.sub(r'\*\*(.*?)\*\*',r'<strong>\1</strong>',s)
    return re.sub(r'`(.*?)`',r'<code>\1</code>',s)
def body(raw):
    result=''
    for block in raw.strip().split('\n\n'):
        if block.startswith('|'):
            rows=block.splitlines()
            result+='<table>'
            for i,line in enumerate(rows):
                if i==1:continue
                tag='td' if i else 'th'
                result+='<tr>'+''.join(f'<{tag}>{inline(c.strip())}</{tag}>' for c in line.strip('|').split('|'))+'</tr>'
            result+='</table>'
        else:result+='<p>'+inline(block)+'</p>'
    return result
for idx,(src,file,title,intro) in enumerate([
('privacy-policy','index','Privacy Policy','What stays on your device, what map providers receive, and how you control your information.'),
('terms-of-use','terms','Terms of Use','Your rights, your responsibilities, and what to expect when using Niyyah.')]):
    raw=(base/f'{src}.md').read_text()
    meta,glance,*sections=raw.split('\n## ')
    items=glance.strip().splitlines()[1:]
    highlights=''.join(f'<li><span>0{i}</span>{inline(x[2:])}</li>' for i,x in enumerate([x for x in items if x.startswith('- ')],1))
    toc=article=''
    for i,block in enumerate(sections,1):
        heading,copy=block.strip().split('\n',1)
        label=escape(heading.split('. ',1)[1])
        toc+=f'<a href="#s{i}"><span>{i:02}</span>{label}</a>'
        article+=f'<section id="s{i}"><h2><span>{i:02}</span>{label}</h2>{body(copy)}</section>'
    coil=''.join(f'<ellipse cx="119" rx="{27+6*math.cos(i*math.pi/24):.2f}" ry="{10+5*math.sin(i*math.pi/24):.2f}" transform="rotate({i*2.5}) rotate({34*math.sin(i*math.pi/24):.2f} 119 0)" stroke="url(#{"lime" if (i+36)%144 < (48 if idx else 88) else "steel"})"/>' for i in range(144))
    links=''.join(f'<a href="{s}.html" '+('aria-current="page"' if s==file else '')+f'>{t}</a>' for s,t in [('index','Privacy Policy'),('terms','Terms of Use')])
    info=inline(meta.strip().split('\n',1)[1]).replace('\n','<br>')
    (out/f'{file}.html').write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} · Niyyah</title><link rel="stylesheet" href="style.css"></head>
<body id="top"><a class="skip" href="#content">Skip to document</a>
<header><div class="wrap"><a class="brand" href="index.html"><i></i>Niyyah</a><nav>{links}</nav></div></header>
<main class="wrap" id="content">
<div class="hero"><div><small>NIYYAH &nbsp; / &nbsp; LEGAL &nbsp; / &nbsp; 0{idx+1}</small><h1>{title}<em>.</em></h1><p>{intro}</p><div class="badge">Effective December 22, 2026</div></div>
<svg aria-hidden="true" viewBox="-164 -164 328 328"><defs>
<linearGradient id="steel" x2=".9" y2=".5"><stop stop-color="#484e50"/><stop offset=".17" stop-color="white"/><stop offset=".45" stop-color="#272929"/><stop offset=".8" stop-color="#eff3ff"/><stop offset="1" stop-color="#474747"/></linearGradient>
<linearGradient id="lime" x2=".9" y2=".5"><stop stop-color="#65851d"/><stop offset=".17" stop-color="#efffc6"/><stop offset=".45" stop-color="#526918"/><stop offset=".8" stop-color="#cdff45"/><stop offset="1" stop-color="#68820d"/></linearGradient></defs>
<g fill="#111410" stroke-width="2.6">{coil}</g></svg></div>
<h2 class="glance">At a glance</h2><ol>{highlights}</ol>
<div class="layout"><aside><details open><summary>On this page</summary>{toc}</details></aside><article><div class="info">{info}</div>{article}</article></div>
</main><footer class="wrap"><span>Niyyah · Built by Jasim</span><a href="mailto:zasimkhan3@gmail.com">Contact ↗</a><a href="#top">Back to top ↑</a></footer>
<script>
const contents=document.querySelector('details')
if(innerWidth<760)contents.open=false
const links=[...contents.querySelectorAll('a')]
function highlight(){{
 let active=links[0]
 for(const link of links)if(document.querySelector(link.hash).getBoundingClientRect().top<150)active=link
 links.forEach(link=>link.classList.toggle('current',link===active))
}}
addEventListener('scroll',highlight,{{passive:true}})
highlight()
</script></body></html>''')
