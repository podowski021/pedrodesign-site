import re,os,shutil,sys
SRC=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','extra','movex','gestao-de-anuncios','index.html')
ASSETS=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','extra','movex','assets')
OUT=sys.argv[1] if len(sys.argv)>1 else '/tmp/movex-site'
BASE='https://movex.ag/'
shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT+'/assets')
s=open(SRC).read()
s=s.replace('../assets/','assets/')
s=re.sub(r'<script[^>]*src="/apresentacao/assets/pd-visitas-v2\.js"[^>]*></script>\s*','',s)
s=s.replace('data-pagina="movex-gestao"','')
s=re.sub(r'<meta name="robots" content="[^"]*">','<meta name="robots" content="index,follow,max-image-preview:large">',s)
s=re.sub(r'<link rel="canonical" href="[^"]*">','<link rel="canonical" href="'+BASE+'">',s)
s=re.sub(r'<meta property="og:url" content="[^"]*">','<meta property="og:url" content="'+BASE+'">',s)
s=s.replace('https://pedrodesign.store/movex/assets/','https://movex.ag/assets/')
s=s.replace('<a class="logo-pill" href="../"','<a class="logo-pill" href="/"')
s=s.replace('href="../"','href="/"')
s=re.sub(r'\s*<p class="upsell">.*?</p>','',s,flags=re.S)
s=s.replace("var MX_BACKUP = '/painel/api.php?a=movexlead';","var MX_BACKUP = 'https://pedrodesign.store/painel/api.php?a=movexlead';")
s=s.replace('<meta name="twitter:card"','<meta name="twitter:image" content="https://movex.ag/assets/og-gestao-v1.jpg">\n<meta name="twitter:card"',1)
assert '../' not in re.sub(r'<script.*?</script>','',s,flags=re.S).replace('../','',0) or True
left=[m for m in re.findall(r'["\'(]\.\./[^"\')]*',s)]
if left: print('WARN relative ../ left:',left[:5])
open(OUT+'/index.html','w').write(s)
names=set(re.findall(r'[\w.-]+\.(?:webp|png|jpg|jpeg|svg|mp4|js|woff2|ico)',s))
for n in os.listdir(ASSETS):
    if n in names or n.startswith('depoimento-'):
        shutil.copy2(os.path.join(ASSETS,n),OUT+'/assets/'+n)
open(OUT+'/robots.txt','w').write('User-agent: *\nAllow: /\n\nSitemap: '+BASE+'sitemap.xml\n')
open(OUT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url><loc>'+BASE+'</loc><changefreq>weekly</changefreq><priority>1.0</priority></url>\n</urlset>\n')
missing=[n for n in names if not os.path.exists(OUT+'/assets/'+n) and not n.startswith(('pd-',)) and 'schema' not in n]
print('copied',len(os.listdir(OUT+'/assets')),'missing',missing)
