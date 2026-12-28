#!/usr/bin/env python3
"""إرسال روابط الصفحات المتغيّرة إلى IndexNow بعد النشر.

الاستخدام:
  python3 tools/indexnow_submit.py                # آخر كوميت منشور (HEAD~1..HEAD)
  python3 tools/indexnow_submit.py --since <rev>  # كل ما تغيّر من <rev> لحد HEAD
  python3 tools/indexnow_submit.py --all          # كل روابط sitemap.xml

القواعد: مفيش تغيير = مفيش إرسال. لو رجع 403 نستنى دقيقتين ونحاول مرة واحدة.
"""
import json,os,re,subprocess,sys,time,urllib.request

ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE='https://arabiccontracts.com/'
def sh(*a):
    return subprocess.run(a,cwd=ROOT,capture_output=True,text=True).stdout

def changed_urls(since):
    files=sh('git','diff','--name-only',since,'HEAD').split()
    urls=[]
    for f in files:
        if f.startswith(('tools/','store/')) or not f.endswith('.html'): continue
        if f=='index.html': urls.append(BASE)
        elif f.endswith('/index.html'): urls.append(BASE+f[:-len('index.html')])
        else: urls.append(BASE+f)
    return sorted(set(urls))

def sitemap_urls():
    s=open(os.path.join(ROOT,'sitemap.xml'),encoding='utf-8').read()
    return re.findall(r'<loc>([^<]+)</loc>',s)

def submit(urls):
    cfg=json.load(open(os.path.join(ROOT,'tools','indexnow.json'),encoding='utf-8'))
    payload=json.dumps({'host':'arabiccontracts.com','key':cfg['key'],
                        'keyLocation':cfg['keyLocation'],'urlList':urls},ensure_ascii=False).encode()
    for attempt in (1,2):
        req=urllib.request.Request(cfg['endpoint'],data=payload,
            headers={'Content-Type':'application/json; charset=utf-8'})
        try:
            with urllib.request.urlopen(req,timeout=30) as r:
                print('IndexNow: %d روابط → %d (محاولة %d)'%(len(urls),r.status,attempt)); return r.status
        except urllib.error.HTTPError as e:
            body=e.read().decode('utf-8','replace')
            print('IndexNow: %d روابط → %d (محاولة %d) %s'%(len(urls),e.code,attempt,body))
            if e.code==403 and attempt==1:
                print('انتظار دقيقتين ثم محاولة أخيرة…'); time.sleep(120); continue
            return e.code
    return None

if __name__=='__main__':
    args=sys.argv[1:]
    if '--all' in args: urls=sitemap_urls()
    else:
        since='HEAD~1'
        if '--since' in args: since=args[args.index('--since')+1]
        urls=changed_urls(since)
    if not urls:
        print('IndexNow: مفيش صفحات متغيّرة — لا إرسال.'); sys.exit(0)
    if len(urls)>10000:
        for i in range(0,len(urls),10000): submit(urls[i:i+10000])
    else:
        submit(urls)
