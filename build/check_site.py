"""Verify the bilingual website's actual navigation and staging/content constraints."""
import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse, unquote
import xml.etree.ElementTree as ET
from blog_content import ARTICLES
from settings import load_settings

ROOT=Path(__file__).resolve().parents[1]
CONFIG,SITE,PROFILE=load_settings()
BASE=CONFIG['base_url'].rstrip('/')

class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tags=[];self.ids=set();self.h1=0;self.structured=[];self.ld=False;self.ldtext=''
    def handle_starttag(self,tag,attrs):
        a=dict(attrs);self.tags.append((tag,a))
        if a.get('id'): self.ids.add(a['id'])
        if tag=='h1':self.h1+=1
        if tag=='script' and a.get('type')=='application/ld+json':self.ld=True;self.ldtext=''
    def handle_data(self,data):
        if self.ld:self.ldtext+=data
    def handle_endtag(self,tag):
        if tag=='script' and self.ld:self.structured.append(json.loads(self.ldtext));self.ld=False

pages={}
for file in SITE.rglob('*.html'):
    page=Page();page.feed(file.read_text());pages[file]=page
    assert page.h1==1,(file,'H1 count',page.h1)
    robots=[a.get('content') for tag,a in page.tags if tag=='meta' and a.get('name')=='robots']
    expected_robots='index,follow' if CONFIG['indexable'] and file.name not in ['404.html','privacy.html','prywatnosc.html'] else 'noindex,follow'
    assert robots==[expected_robots],(file,'indexing profile',robots,expected_robots)
    text=file.read_text()
    for forbidden in ['FORM_ENDPOINT','data-count=','UKCA','5 000','5000','case-studies/','fonts.googleapis.com','ISO 9001']:
        assert forbidden not in text,(file,'unapproved content',forbidden)

def resolve(route):
    result=SITE/unquote(route).lstrip('/')
    return result/'index.html' if result.is_dir() else result

for file,page in pages.items():
    for tag,a in page.tags:
        for attr in (['href'] if tag in ['a','link'] else ['src'] if tag in ['img','script'] else []):
            value=a.get(attr,'');url=urlparse(value)
            if not value or url.scheme in ['mailto','tel','data']:continue
            if url.netloc and url.netloc!=urlparse(BASE).netloc:continue
            dest=resolve(url.path) if url.path.startswith('/') else (file.parent/url.path if url.path else file)
            if dest.is_dir():dest=dest/'index.html'
            assert dest.exists(),(file,'missing target',value)
            if url.fragment and dest.suffix=='.html':assert unquote(url.fragment) in pages[dest].ids,(file,'missing anchor',value)
        if tag=='img':assert 'alt' in a and a.get('width') and a.get('height'),(file,'image attributes')
    if file.name=='404.html':continue
    canonical=[a['href'] for tag,a in page.tags if tag=='link' and a.get('rel')=='canonical']
    rel=file.relative_to(SITE).as_posix()
    route='/'+(rel[:-10] if rel.endswith('index.html') else rel)
    assert canonical==[BASE+route],(file,'canonical',canonical,route)
    alternates={a['hreflang']:a['href'] for tag,a in page.tags if tag=='link' and a.get('rel')=='alternate'}
    assert set(alternates)=={'en','pl','x-default'},(file,'languages')
    for language,target in alternates.items():
        other=pages[resolve(urlparse(target).path)]
        reciprocal={a['hreflang']:a['href'] for tag,a in other.tags if tag=='link' and a.get('rel')=='alternate'}
        assert reciprocal==alternates,(file,'non-reciprocal language links')
    assert page.structured,(file,'structured data')
    if PROFILE=='production' and route in ['/','/pl/']:
        assert {'1','about','offer','projects','why','works','contact'}<=page.ids,(file,'legacy homepage bookmarks')
    postings=[node for graph in page.structured for node in graph.get('@graph',[]) if node.get('@type')=='BlogPosting']
    if '/blog/' in route and route not in ['/blog/','/pl/blog/']:
        assert len(postings)==1,(file,'article structured data')
        posting=postings[0]
        assert posting['url']==canonical[0] and posting['mainEntityOfPage']['@id']==canonical[0]+'#webpage',(file,'article identity')
        assert posting['datePublished'] and posting['dateModified'],(file,'article dates')
        assert any(tag=='time' and a.get('datetime')==posting['datePublished'] for tag,a in page.tags),(file,'visible publication date')
        assert any(tag=='a' and a.get('href')==('/pl/blog/' if route.startswith('/pl/') else '/blog/') for tag,a in page.tags),(file,'blog hub link')
        assert not any('mobile-contact' in a.get('class','').split() for tag,a in page.tags),(file,'unobstructed reading')
    for form in [a for tag,a in page.tags if tag=='form']:
        assert not form.get('action','').startswith('mailto:'),(file,'native mailto form action')
        if not CONFIG.get('form_endpoint'):
            assert form.get('action','').startswith('/') and form.get('method')=='post',(file,'same-origin fallback')
            assert any(tag=='fieldset' and a.get('class')=='form-fields' and 'disabled' in a for tag,a in page.tags),(file,'inactive native form before handlers')
            assert any(tag=='button' and a.get('id')=='prepare-enquiry' and a.get('type')=='button' for tag,a in page.tags),(file,'draft button must not submit natively')

tree=ET.parse(SITE/'sitemap.xml')
urls=[node.text for node in tree.findall('.//{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
expected={BASE+'/'+(file.relative_to(SITE).as_posix()[:-10] if file.name=='index.html' else file.relative_to(SITE).as_posix()) for file in pages if file.name not in ['404.html','privacy.html','prywatnosc.html']}
assert len(urls)==len(set(urls)) and set(urls)==expected,('sitemap coverage',set(urls)^expected)
assert all(resolve(urlparse(url).path) in pages for url in urls)
for key,article in ARTICLES.items():
    for language,index in [('en',0),('pl',1)]:
        page=pages[resolve(article['routes'][index])]
        companion=ARTICLES[article[language]['next_article']]['routes'][index]
        assert any(tag=='a' and a.get('href')==companion for tag,a in page.tags),(key,language,'companion article link')
assert 'Disallow: /' not in (SITE/'robots.txt').read_text()
if PROFILE=='staging':assert (SITE/'CNAME').read_text().strip()=='adexabc.com'
if PROFILE=='production':
    assert not (SITE/'CNAME').exists(), 'GitHub staging CNAME must not be deployed to cyber_Folks'
    assert not (SITE/'assets/hero.mp4').exists(), 'Production does not need the unused video'
    for file in pages:
        assert 'adexabc.com' not in file.read_text(),(file,'staging URL in production')
print(f'PASS: {PROFILE}, {len(pages)} HTML pages, links and anchors, reciprocal languages, metadata, indexing and content constraints.')
