#!/usr/bin/env python3
"""Builds the docs website: content/*.md + nav.json -> site/   (python3 build.py)"""
import html, json, os, re, shutil, datetime
import markdown
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'site')
BASE = 'https://docs.travelbookingpanel.com'
MAIN = 'https://travelbookingpanel.com'
WA = 'https://wa.me/923207560200?text=' + 'Hi!%20I%20have%20a%20question%20about%20the%20TravelBookingPanel%20docs.'
SECTION_ICON = {'Start': 'flag-checkered', 'Admin panel': 'gears', 'Agent panel': 'briefcase', 'Customer': 'user'}
e = lambda s: html.escape(s, quote=True)


def icon(name):
    s = open(f'{HERE}/icons/{name}.svg').read()
    s = re.sub(r'<!--.*?-->', '', s, flags=re.S)
    return s.replace('<svg ', '<svg class="i" aria-hidden="true" ', 1)


def load(path):
    raw = open(f'{HERE}/content/{path}.md', encoding='utf-8').read()
    _, head, body = raw.split('---\n', 2)
    meta = dict(l.split(': ', 1) for l in head.strip().splitlines())
    return meta, body.strip()


def figure(m):
    alt, name = m.group(1), m.group(2)
    w, h = Image.open(f'{HERE}/static/img/{name}.webp').size
    return (f'\n\n<figure><a href="/img/{name}.webp" class="shot" data-zoom><img src="/img/{name}.webp" alt="{e(alt)}" '
            f'width="{w}" height="{h}" loading="lazy" decoding="async"></a><figcaption>{e(alt)}</figcaption></figure>\n\n')


def render(body):
    body = re.sub(r'^!\[([^\]]*)\]\(([\w-]+)\)\s*$', figure, body, flags=re.M)
    md = markdown.Markdown(extensions=['tables', 'fenced_code', 'admonition', 'toc', 'sane_lists', 'md_in_html'],
                           extension_configs={'toc': {'toc_depth': '2-3'}})
    out = md.convert(body)
    out = out.replace('<table>', '<div class="tbl"><table>').replace('</table>', '</table></div>')
    out = re.sub(r'<pre><code[^>]*>', '<div class="code"><button type="button" data-copy>Copy</button><pre><code>', out).replace('</code></pre>', '</code></pre></div>')
    ic = {'tip': 'lightbulb', 'note': 'circle-info', 'example': 'circle-info', 'warning': 'triangle-exclamation', 'danger': 'circle-exclamation'}
    out = re.sub(r'<div class="admonition (\w+)">\n<p class="admonition-title">(.*?)</p>',
                 lambda m: f'<div class="note {m[1]}">{icon(ic[m[1]])}<p class="note-t">{m[2]}</p>', out)
    out = re.sub(r'<a href="(https?://(?!docs\.))', r'<a target="_blank" rel="noopener" href="\1', out)
    toc = [(t['id'], t['name']) for t in md.toc_tokens] if md.toc_tokens else []
    return out, toc


url = lambda p: '/' if p == 'index' else f'/{p}/'
nav = json.load(open(f'{HERE}/nav.json'))
pages = [(s['section'], p) for s in nav for p in s['pages']]
data = {p: load(p) for _, p in pages}
today = datetime.date.today()

shutil.rmtree(OUT, ignore_errors=True)
shutil.copytree(f'{HERE}/static', OUT)
ver = str(int(datetime.datetime.now().timestamp()))


def sidebar(cur):
    o = ''
    for s in nav:
        on = cur in s['pages']
        o += f'<details{" open" if on or s["section"] == "Start" else ""}><summary>{icon(SECTION_ICON[s["section"]])}<span>{s["section"]}</span>{icon("chevron-down")}</summary><ul>'
        for p in s['pages']:
            o += f'<li><a href="{url(p)}"{" aria-current=page" if p == cur else ""}>{icon(data[p][0]["icon"])}{e(data[p][0]["title"])}</a></li>'
        o += '</ul></details>'
    return o


def layout(cur, title, desc, main, toc='', canonical=None):
    t = 'TravelBookingPanel documentation' if cur == 'index' else f'{title} | TravelBookingPanel docs'
    can = f'<link rel="canonical" href="{BASE}{canonical}">' if canonical else '<meta name="robots" content="noindex">'
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t)}</title><meta name="description" content="{e(desc)}">{can}
<meta property="og:title" content="{e(t)}"><meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{BASE}/img/dashboard.webp"><meta property="og:type" content="article">
<link rel="icon" href="/favicon.png?v={ver}"><link rel="preload" href="/fonts/jakarta-variable-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/docs.css?v={ver}"><script src="/docs.js?v={ver}" defer></script></head><body>
<a class="skip" href="#content">Skip to content</a>
<header class="top"><div class="bar">
<button type="button" class="menu" aria-label="Open the menu" aria-expanded="false" aria-controls="side">{icon("bars")}</button>
<a class="brand" href="/"><img src="/logo.png?v={ver}" alt="TravelBookingPanel" width="177" height="42"><span>Docs</span></a>
<button type="button" class="find" data-search>{icon("magnifying-glass")}<span>Search the docs</span><kbd>Ctrl K</kbd></button>
<nav aria-label="Website"><a href="{MAIN}">Main site</a><a href="{MAIN}/pricing">Pricing</a><a class="btn" href="{MAIN}/demo">Live demo</a></nav>
</div></header>
<div class="wrap"><aside id="side" class="side"><nav aria-label="Documentation">{sidebar(cur)}</nav><p class="side-x"><a href="{MAIN}">Main site</a><a href="{MAIN}/pricing">Pricing</a><a href="{MAIN}/demo">Live demo</a></p></aside>
<main id="content">{main}</main>{toc}</div>
<div class="shade" hidden></div>
<dialog class="search" aria-label="Search the docs"><form method="dialog">{icon("magnifying-glass")}<input type="search" placeholder="Search, for example wallet or refund" aria-label="Search the docs" autocomplete="off"><button aria-label="Close">{icon("xmark")}</button></form><div class="hits" aria-live="polite"></div></dialog>
<dialog class="zoom" aria-label="Screenshot"><button type="button" aria-label="Close">{icon("xmark")}</button><img alt=""></dialog>
</body></html>'''


index, order = [], [p for _, p in pages]
for n, (section, p) in enumerate(pages):
    meta, body = data[p]
    content, toc = render(body)
    prev, nxt = (order[n - 1] if n else None), (order[n + 1] if n + 1 < len(order) else None)
    pager = '<nav class="pager" aria-label="Pages">'
    pager += f'<a href="{url(prev)}"><small>Previous</small>{e(data[prev][0]["title"])}</a>' if prev else '<span></span>'
    pager += f'<a class="next" href="{url(nxt)}"><small>Next</small>{e(data[nxt][0]["title"])}</a>' if nxt else ''
    pager += '</nav>'
    crumb = '' if p == 'index' else f'<p class="crumb">{e(section)}</p>'
    main = f'''<article>{crumb}<div class="head"><h1>{e(meta["title"])}</h1><button type="button" class="copy" data-page="{url(p)}index.md">{icon("copy")}<span>Copy page</span></button></div>
<p class="lead">{e(meta["description"])}</p>{content}</article>
<div class="help"><p><b>Did this not answer your question?</b> A person from our team will help you.</p><a class="btn" href="{WA}" target="_blank" rel="noopener">{icon("whatsapp")}Ask on WhatsApp</a></div>
{pager}<footer>© {today.year} TRAVEL BOOKING PANEL (PRIVATE) LIMITED. <a href="{MAIN}/terms-of-service">Terms</a> <a href="{MAIN}/privacy-policy">Privacy</a></footer>'''
    side = ''
    if toc:
        side = '<aside class="toc"><p>On this page</p>' + ''.join(f'<a href="#{i}">{t}</a>' for i, t in toc) + '</aside>'
    d = os.path.join(OUT, '' if p == 'index' else p)
    os.makedirs(d, exist_ok=True)
    open(f'{d}/index.html', 'w', encoding='utf-8').write(layout(p, meta['title'], meta['description'], main, side or '<aside class="toc"></aside>', url(p)))
    open(f'{d}/index.md', 'w', encoding='utf-8').write(f'# {meta["title"]}\n\n{meta["description"]}\n\n' + re.sub(r'\]\(([\w-]+)\)', rf']({BASE}/img/\1.webp)', body).replace('](/', f']({BASE}/') + '\n')
    text = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<figure>.*?</figure>|<[^>]+>', ' ', content, flags=re.S)))
    index.append({'u': url(p), 't': meta['title'], 's': section, 'd': meta['description'], 'h': [[i, html.unescape(x)] for i, x in toc], 'x': text})

json.dump(index, open(f'{OUT}/search.json', 'w', encoding='utf-8'), ensure_ascii=False)
open(f'{OUT}/404.html', 'w').write(layout('', 'Page not found', 'This page does not exist.', '<article><h1>We cannot find this page</h1><p class="lead">It may have moved. Search the docs, or start from the <a href="/">first page</a>.</p></article>', '<aside class="toc"></aside>'))
open(f'{OUT}/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{BASE}{url(p)}</loc><lastmod>{today}</lastmod></url>' for p in order) + '</urlset>')
open(f'{OUT}/robots.txt', 'w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n')
open(f'{OUT}/.nojekyll', 'w').write('')
# every internal link and anchor must exist
bad = []
for p in order:
    h = open(os.path.join(OUT, '' if p == 'index' else p, 'index.html'), encoding='utf-8').read()
    for link in re.findall(r'href="(/[^"?]*|#[^"]*)"', h):
        path, _, a = link.partition('#')
        f = OUT + (path or url(p)); f += 'index.html' if f.endswith('/') else ''
        if not os.path.isfile(f): bad.append((p, link))
        elif a and a != 'content' and f'id="{a}"' not in open(f, encoding='utf-8').read(): bad.append((p, link))
if bad: raise SystemExit(f'Broken links: {bad}')
print(f'{len(order)} pages built in site/')
