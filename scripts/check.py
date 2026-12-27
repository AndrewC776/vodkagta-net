#!/usr/bin/env python3
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse
import json, xml.etree.ElementTree as ET, re, sys
root=Path(__file__).resolve().parents[1];docs=root/'docs'
slugs=['','mods','settings','launcher','download','versions','github']
allowed={'www.rockstargames.com','support.rockstargames.com','github.com','www.keengamer.com','beebom.com','www.huntress.com','learn.microsoft.com','support.microsoft.com'}
class Parser(HTMLParser):
 def __init__(self):
  super().__init__();self.h1=0;self.title=[];self.intitle=False;self.desc=[];self.canonical=[];self.robots=[];self.links=[];self.schema=[];self.in_schema=False;self.scripts=[]
 def handle_starttag(self,t,attrs):
  a=dict(attrs)
  if t=='h1':self.h1+=1
  elif t=='title':self.intitle=True
  elif t=='meta' and a.get('name')=='description':self.desc.append(a.get('content'))
  elif t=='meta' and a.get('name')=='robots':self.robots.append(a.get('content'))
  elif t=='link' and a.get('rel')=='canonical':self.canonical.append(a.get('href'))
  elif t=='a':self.links.append(a.get('href',''))
  elif t=='script':
   if a.get('src'):self.scripts.append(a['src'])
   else:self.in_schema=a.get('type')=='application/ld+json'
 def handle_endtag(self,t):
  if t=='title':self.intitle=False
  if t=='script':self.in_schema=False
 def handle_data(self,d):
  if self.intitle:self.title.append(d)
  if self.in_schema:self.schema.append(d)
titles=set();descs=set();can=[];indexable=(docs/'CNAME').exists()
for slug in slugs:
 f=docs/slug/'index.html';s=f.read_text();p=Parser();p.feed(s)
 assert p.h1==1 and len(p.title)==1 and len(p.desc)==1 and len(p.canonical)==1 and len(p.robots)==1,slug
 assert p.title[0] not in titles and p.desc[0] not in descs,slug
 assert len(p.title[0])<=74 and 40<len(p.desc[0])<181,slug
 titles.add(p.title[0]);descs.add(p.desc[0]);can+=p.canonical
 assert p.canonical[0].endswith('/'+slug+'/' if slug else '/'),slug
 assert p.robots==(['index,follow'] if indexable else ['noindex,follow'])
 schema=json.loads(''.join(p.schema));assert schema['url']==p.canonical[0] and schema['@type']=='WebPage'
 assert 'Unofficial guide site' in s and 'No game files' in s
 for l in p.links:
  u=urlparse(l)
  if u.scheme:
   assert u.scheme=='https' and u.hostname in allowed,(slug,l)
   if u.hostname=='github.com':assert u.path=='/github/dmca/blob/master/2026/12/2026-12-22-take-two.md',l
  elif not l.startswith('#'):
   target=(f.parent/u.path).resolve()
   assert target==docs.resolve() or docs.resolve() in target.parents,(slug,l)
   if target.is_dir():target=target/'index.html'
   assert target.is_file(),(slug,l)
 assert p.scripts==(['../assets/hash.js'] if slug=='download' else []),slug
 assert not re.search(r'https?://[^"\s]*(mediafire|gtahub|vodka\.build|skuza-oss/vodka)',s,re.I),slug
 print('PASS',slug or '/',p.robots[0],len(p.links),'links')
ns={'x':'http://www.sitemaps.org/schemas/sitemap/0.9'}
urls=[x.text for x in ET.parse(docs/'sitemap.xml').findall('x:url/x:loc',ns)]
assert urls==can
assert len(list(docs.rglob('index.html')))==7
assert not any(x.suffix.lower() in {'.exe','.dll','.iso','.rom','.zip','.swf'} for x in docs.rglob('*'))
assert 'record/' in (root/'.gitignore').read_text()
print('PASS 7 unique pages, 7 sitemap URLs, internal navigation, allowed sources and no binary assets')
