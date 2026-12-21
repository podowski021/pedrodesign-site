"""Pacote do movex.ag: / = links, /gestao/, /funil-start/, /projetos/, assets/ comum.
Uso: python3 src/tools/export-movex.py <pasta de saida>
/diagnostico/ (Raio-X) ja existe no servidor da Movex e NAO faz parte do pacote."""
import re,os,shutil,sys
MX=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','extra','movex')
ASSETS=os.path.join(MX,'assets')
OUT=sys.argv[1] if len(sys.argv)>1 else '/tmp/movex-site'
BASE='https://movex.ag/'
PAGES=[('','','og-home-v1.jpg'),('gestao-de-anuncios','gestao','og-gestao-v1.jpg'),
       ('funil-start','funil-start','og-funil-start-v1.jpg'),('projetos','projetos','og-projetos-v1.jpg')]
shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT+'/assets')
allhtml=''
for src,slug,og in PAGES:
    h=open(os.path.join(MX,src,'index.html')).read()
    url=BASE+(slug+'/' if slug else '')
    h=re.sub(r'<script[^>]*src="/apresentacao/assets/pd-visitas-v2\.js"[^>]*></script>\s*','',h)
    h=re.sub(r'\s*data-pagina="[^"]*"','',h)
    h=re.sub(r'href="(?:\.\./)?gestao-de-anuncios/"','href="/gestao/"',h)
    h=re.sub(r'href="(?:\.\./)?funil-start/"','href="/funil-start/"',h)
    h=re.sub(r'href="(?:\.\./)?projetos/"','href="/projetos/"',h)
    h=re.sub(r'href="\.\.?/"','href="/"',h)
    if not slug:
        h=re.sub(r'<title>[^<]*</title>','<title>Movex | Agência de Tráfego e Performance</title>',h)
        h=re.sub(r'(<meta property="og:title" content=")[^"]*','\\1Movex | Agência de Tráfego e Performance',h)
    h=re.sub(r'<meta name="robots" content="[^"]*">','<meta name="robots" content="index,follow,max-image-preview:large">',h)
    h=re.sub(r'<link rel="canonical"[^>]*>\s*|<meta property="og:url"[^>]*>\s*|<meta property="og:image"[^>]*>\s*|<meta name="twitter:image"[^>]*>\s*','',h)
    img=BASE+'assets/'+og
    h=h.replace('<meta property="og:title"','<link rel="canonical" href="'+url+'">\n<meta property="og:url" content="'+url+'">\n<meta property="og:image" content="'+img+'">\n<meta name="twitter:image" content="'+img+'">\n<meta property="og:title"',1)
    h=h.replace('https://pedrodesign.store/movex/assets/',BASE+'assets/')
    h=h.replace("var MX_BACKUP = '/painel/api.php?a=movexlead';","var MX_BACKUP = 'https://pedrodesign.store/painel/api.php?a=movexlead';")
    assert '<link rel="canonical" href="'+url+'"' in h, slug
    d=os.path.join(OUT,slug); os.makedirs(d,exist_ok=True)
    open(os.path.join(d,'index.html'),'w').write(h); allhtml+=h
allhtml+=open(ASSETS+'/movex.css').read()
names=set(re.findall(r'[\w.-]+\.(?:webp|png|jpg|jpeg|svg|mp4|js|css|woff2|ico)\b',allhtml))
for n in os.listdir(ASSETS):
    if n in names or n.startswith('depoimento-'): shutil.copy2(os.path.join(ASSETS,n),OUT+'/assets/'+n)
open(OUT+'/robots.txt','w').write('User-agent: *\nAllow: /\n\nSitemap: '+BASE+'sitemap.xml\n')
open(OUT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('  <url><loc>'+BASE+u+'</loc></url>\n' for u in ('','gestao/','funil-start/','projetos/','diagnostico/'))+'</urlset>\n')
print('assets',len(os.listdir(OUT+'/assets')),'nao achados:',[n for n in names if not os.path.exists(OUT+'/assets/'+n)])
