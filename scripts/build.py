#!/usr/bin/env python3
import os,sys,json,shutil
from pathlib import Path
from html import escape
from urllib.parse import urlparse
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/"src"))
from editorial import *
base=os.getenv("SITE_URL","https://andrewc776.github.io/vodkagta-net").rstrip("/")
indexable=os.getenv("INDEXABLE","0")=="1"
allowed={"https://andrewc776.github.io/vodkagta-net","https://vodkagta.net"}
if base not in allowed or (indexable and base!="https://vodkagta.net"):
 raise SystemExit("Only verified release origin may be indexable")
docs=root/"docs";docs.mkdir(exist_ok=True);shutil.copytree(root/"src/assets",docs/"assets",dirs_exist_ok=True)
def esc(x):return escape(str(x),quote=True)
def url(slug):return base+"/"+(slug+"/" if slug else "")
def link(slug,depth):return ("../" if depth else "./")+(slug+"/" if slug else "")
def page_html(page,d):
 slug=page["slug"];prefix="../" if d else "./";canonical=url(slug)
 nav=''.join('<a href="'+link(p["slug"],d)+'"'+(' aria-current="page"' if p["slug"]==slug else '')+'>'+esc(p["nav"])+'</a>' for p in PAGES)
 rel=[p for p in PAGES if p["slug"] in page["related"]]
 side=''.join('<li><a href="'+link(p["slug"],d)+'">'+esc(p["nav"])+' →</a></li>' for p in rel)
 directory=''.join('<a href="'+link(p["slug"],d)+'">'+esc(p["nav"])+' → <small>'+esc(p["desc"])+'</small></a>' for p in rel)
 structured={"@context":"https://schema.org","@type":"WebPage","name":page["title"],"url":canonical,"description":page["desc"],"inLanguage":"en","dateModified":DATE,"isPartOf":{"@type":"WebSite","name":"VodkaGTA","url":url("")}}
 return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{esc(page["title"])}</title><meta name="description" content="{esc(page["desc"])}"><meta name="robots" content="{"index,follow" if indexable else "noindex,follow"}"><link rel="canonical" href="{canonical}"><link rel="icon" href="{prefix}assets/icon.svg" type="image/svg+xml"><link rel="stylesheet" href="{prefix}assets/style.css"><meta property="og:type" content="website"><meta property="og:title" content="{esc(page["title"])}"><meta property="og:description" content="{esc(page["desc"])}"><meta property="og:url" content="{canonical}"><meta name="twitter:card" content="summary"><script type="application/ld+json">{json.dumps(structured,ensure_ascii=False).replace("<",chr(92)+"u003c")}</script></head><body>
<a href="#content" class="skip">Skip to content</a><header><div class="wrap"><a class="brand" href="{link("",d)}"><span class="brand-mark" aria-hidden="true">V</span>Vodka<em>GTA</em></a><nav aria-label="Guide navigation">{nav}</nav></div></header>
<main id="content"><section class="hero"><div class="wrap hero-inner"><div><div class="eyebrow">{esc(page["category"])} · Checked {DATE}</div><h1>{esc(page["h1"])}</h1><p>{esc(page["intro"])}</p></div><div class="status-graphic"><div class="rings" aria-hidden="true"><span>!</span></div><div><strong>Unofficial status reference</strong><small>No game or launcher downloads.</small></div></div></div></section>
<div class="wrap content"><article class="article"><div class="breadcrumbs"><a href="{link("",d)}">Home</a>{" / "+esc(page["nav"]) if slug else " / Overview"}</div>{page["body"]}<section><h2>Continue exploring</h2><div class="directory">{directory}</div></section></article>
<aside><h2>Evidence boundary</h2><p class="side-note">Official sources and reported claims are separated. No downloads, mirrors or game files. Last editorial check: {DATE}.</p><h2>Related pages</h2><ul>{side}</ul><h2>Sources</h2><ul>{"".join('<li>'+src(k)+'</li>' for k in page["sources"])}</ul></aside></div></main>
<footer class="footer"><div class="wrap"><strong>VodkaGTA · independent information</strong><p>Unofficial guide site — not affiliated with Rockstar Games, Take-Two Interactive or SKUZA. Product names identify the subject of reporting; all rights belong to their respective owners.</p><p>No advertising, cookies or analytics scripts are implemented. The SHA-256 checker processes files locally and does not upload them. Hosting providers may maintain ordinary request logs. No game files, binaries or mods are distributed. See <a href="{link("github",d)}">public records</a> and <a href="{link("download",d)}">file safety</a> for scope.</p><p>Source review: {DATE}</p></div></footer>
{('<script src="'+prefix+'assets/hash.js" defer></script>') if slug=="download" else ""}</body></html>'''
for page in PAGES:
 target=docs/page["slug"];target.mkdir(exist_ok=True);(target/"index.html").write_text(page_html(page,bool(page["slug"])),encoding="utf-8")
(docs/"404.html").write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Page not found | VodkaGTA</title></head><body><main><h1>Page not found</h1><p>This page does not contain a game download.</p><a href="'+url("")+'">Return to the guide</a></main></body></html>')
(docs/".nojekyll").write_text("")
(docs/"robots.txt").write_text("User-agent: *\nAllow: /\n"+("Sitemap: "+base+"/sitemap.xml\n" if indexable else "# Preview: all guide pages carry noindex.\n"))
(docs/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('<url><loc>'+url(p["slug"])+'</loc><lastmod>'+DATE+'</lastmod></url>\n' for p in PAGES)+'</urlset>\n')
if indexable:(docs/"CNAME").write_text("vodkagta.net\n")
else:(docs/"CNAME").unlink(missing_ok=True)
print("Generated",len(PAGES),"guide pages",base,"indexable",indexable)
