import json,shutil,subprocess,pathlib,re,time,threading,functools,http.server,glob
from html.parser import HTMLParser
from PIL import Image
ROOT=pathlib.Path(__file__).resolve().parent.parent; W=pathlib.Path('/tmp/qa'); results=[]
def check(name,ok,note=''): results.append((name,bool(ok))); print('PASS' if ok else 'FAIL',name,note)
def fresh():
    shutil.rmtree(W,ignore_errors=True); shutil.copytree(ROOT,W,ignore=shutil.ignore_patterns('node_modules','dist','.astro','.git'))
    (W/'node_modules').symlink_to(ROOT/'node_modules')
    for f in (W/'src/content/products').glob('*.json'): f.unlink()
def put(path,data): p=W/path; p.parent.mkdir(parents=True,exist_ok=True); p.write_text(json.dumps(data))
def build():
    shutil.rmtree(W/'.astro',ignore_errors=True)
    r=subprocess.run('npm run build',shell=True,cwd=W,capture_output=True,text=True); return r.returncode==0,r.stdout+r.stderr
def page(p): return (W/'dist'/p).read_text()
def store(n,kind):
    for c in ('a','b'): put(f'src/content/categories/{c}.json',{'name':'Category '+c})
    for i in range(n):
        Image.new('RGB',(900,1200),(i%256,(i*7)%256,120)).save(W/f'src/assets/uploads/{i}.png')
        put(f'src/content/products/p{i}.json',{'title':f'{kind} {i}','summary':'Temporary test item','price':i+1,'published':True,'category':'ab'[i%2],'featured':i==1,'image':f'/src/assets/uploads/{i}.png','checkout':f'https://buy.polar.sh/test_{i}','order':i})
    put('src/content/products/draft.json',{'title':'SECRETDRAFT','summary':'x','price':1,'published':False})
def links():
    bad=set()
    for f in (W/'dist').rglob('*.html'):
        for u in re.findall(r'(?:href|src)="(/[^"#?]*)',f.read_text()):
            t=W/'dist'/u.lstrip('/')
            if not (t.is_file() or (t/'index.html').is_file()): bad.add(u)
    return bad
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass

def browser(n):
    from playwright.sync_api import sync_playwright
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(W/'dist'))); threading.Thread(target=s.serve_forever,daemon=True).start()
    base=f'http://127.0.0.1:{s.server_port}'
    with sync_playwright() as p:
        b=p.chromium.launch(); g=b.new_page(viewport={'width':375,'height':800}); errs=[]; g.on('pageerror',lambda e:errs.append(str(e)))
        g.route(re.compile(r'^https?://(?!127\.0\.0\.1).*'),lambda r:r.abort())
        for path in ['/','/products/p0/','/shop/']:
            g.goto(base+path); g.wait_for_load_state('load'); check(f'{n}: no sideways scroll {path}',not g.evaluate('document.documentElement.scrollWidth>innerWidth'))
        g.goto(base+'/products/p0/'); g.locator('article img').count() and check(f'{n}: product image loads',g.eval_on_selector('article img','i=>i.complete&&i.naturalWidth>0'))
        g.goto(base+'/shop/'); cards=lambda:g.locator('li.card').count()
        if n>=6:
            check(f'{n}: page size',cards()==min(n,20))
            g.fill('input[data-q]',f' {n-1}'); check(f'{n}: search',cards()>=1 and str(n-1) in g.locator('li.card').first.inner_text())
            g.fill('input[data-q]','zzzz'); check(f'{n}: empty result',g.locator('[data-empty]').is_visible())
            g.click('[data-clear]'); g.fill('input[data-max]','3'); check(f'{n}: price filter',cards()==3)
            g.click('[data-clear]'); g.select_option('select[data-cat]','a'); check(f'{n}: category filter',cards()==min((n+1)//2,20))
            g.click('[data-clear]'); g.select_option('select[data-sort]','high'); check(f'{n}: sort by price',f' {n-1}' in g.locator('li.card').first.inner_text())
            g.click('[data-clear]'); g.check('input[data-feat]'); check(f'{n}: featured filter',cards()==1); g.click('[data-clear]')
            if n>20: g.click('[data-next]'); check(f'{n}: pagination',g.locator('[data-n]').inner_text().startswith('Page 2'))
        check(f'{n}: no script errors',not errs,str(errs[:2])); b.close()
    s.shutdown()
for n,kind in [(1,'Fox Wall Art'),(5,'Canva Template'),(25,'Digital Planner'),(100,'Printable'),(500,'Digital Product')]:
    fresh(); store(n,kind); put('src/content/settings.json',{'name':'QA Store','url':'https://example.com'})
    t=time.time(); ok,log=build(); secs=time.time()-t
    check(f'{n}: build',ok,f'{secs:.0f}s'); 
    if not ok: print(log[-1500:]); continue
    files=[f for f in (W/'dist').rglob('*') if f.is_file()]
    check(f'{n}: product pages',len(list((W/'dist/products').glob('*/index.html')))==n)
    check(f'{n}: layout',('<article class="product' in page('index.html'))==(n==1))
    check(f'{n}: draft hidden',not any(b'SECRETDRAFT' in f.read_bytes() for f in files))
    check(f'{n}: links unique',all(f'href="https://buy.polar.sh/test_{i}"' in page(f'products/p{i}/index.html') for i in range(n)))
    check(f'{n}: broken links',not links(),str(list(links())[:3]))
    check(f'{n}: sitemap',page('sitemap.xml').count('/products/')==n and 'draft' not in page('sitemap.xml'))
    check(f'{n}: metadata','<title>'+f'{kind} 0 | QA Store' in page('products/p0/index.html') and 'href="https://example.com/products/p0/"' in page('products/p0/index.html') and '"price":1' in page('products/p0/index.html'))
    check(f'{n}: free-tier limits',len(files)<20000 and max(f.stat().st_size for f in files)<25*2**20,f'{len(files)} files, {sum(f.stat().st_size for f in files)/1e6:.0f} MB')
    browser(n)
# edge cases
fresh(); put('src/content/products/p0.json',{'title':'Unbroken'*25,'summary':'x','price':5,'published':True,'salePrice':'','date':'','image':'/src/assets/uploads/gone.png','checkout':''})
ok,log=build(); check('long title, missing image, empty fields build',ok,log[-600:] if not ok else '')
check('fallback image and disabled button',ok and 'Preview image coming soon' in page('products/p0/index.html') and 'disabled' in page('products/p0/index.html')); browser(1)
Image.new('RGB',(120,150)).save(W/'src/assets/uploads/s.JPG'); put('src/content/products/p0.json',{'title':'T','summary':'x','price':9,'published':True,'image':'/src/assets/uploads/s.JPG'})
ok,log=build(); check('tiny upper-case .JPG shows, price change applies',ok and '<img' in page('products/p0/index.html') and '$9.00' in page('products/p0/index.html'),log[-600:] if not ok else '')
for theme in ['minimal','boutique','pastel','business','luxury']:
    put('src/content/branding.json',{'theme':theme,'customColors':True,'primary':'#123456'})
    ok,_=build(); check(f'theme and colour: {theme}',ok and all(f'data-theme="{theme}"' in f.read_text() and '--primary:#123456' in f.read_text() for f in (W/'dist').rglob('*.html')))
(W/'src/content/products/p0.json').unlink(); ok,_=build(); check('deleted product disappears; zero products',ok and not (W/'dist/products/p0').exists() and 'Coming soon' in page('index.html'))
for url in ['javascript:alert(1)','https://evil.example/pay','http://buy.polar.sh/x']:
    put('src/content/products/bad.json',{'title':'B','summary':'x','price':1,'published':True,'checkout':url}); check('bad checkout rejected: '+url,not build()[0])
(W/'src/content/products/bad.json').unlink()
put('src/content/products/Same.json',{'title':'a','summary':'x','price':1}); put('src/content/products/same.json',{'title':'b','summary':'x','price':1}); ok,log=build(); check('duplicate slug rejected',not ok and 'share one web address' in log)
(W/'src/content/products/same.json').unlink(); (W/'src/assets/uploads/original.zip').write_text('x'); check('paid-file type rejected',not build()[0])
print(f"\n{sum(o for _,o in results)}/{len(results)} passed; failed: {[n for n,o in results if not o]}")
