"""Data collection (public sources reachable from the workspace shell).
Usage:
  python3 collect.py yt "<query>" [--shorts] [--n 20]      -> YouTube search results (title, channel, views, age, length) as JSON
  python3 collect.py suggest "<seed>" [--expand]            -> YouTube autocomplete (demand signal; --expand adds 'seed a..z')
  python3 collect.py channel                                 -> public view counts of our own YouTube Shorts (snapshot)
  python3 collect.py trends [GEO]                           -> Google Trends daily trending searches RSS (US default)
Every record carries source, url, fetched_at so research stays traceable. Never invent numbers: if parsing fails a field is null.
"""
import sys,json,re,urllib.request,urllib.parse,datetime,string
UA={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36','Accept-Language':'en-US,en;q=0.9'}
now=lambda:datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
def get(u):
  return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=20).read().decode('utf-8','replace')
def num(s):
  if not s:return None
  s=s.replace(',','').lower();m=re.search(r'([\d.]+)\s*([km]?)',s)
  if not m:return None
  v=float(m.group(1));return int(v*{'':1,'k':1e3,'m':1e6}[m.group(2)])
def age_days(t):
  if not t:return None
  t=t.lower().replace('streamed','').strip()
  m=re.search(r'(\d+)\s*(seconds?|secs?|s|minutes?|mins?|hours?|hrs?|h|days?|d|weeks?|wks?|w|months?|mos?|years?|yrs?|y)\b',t)
  if not m:return None
  n=int(m.group(1));u=m.group(2)
  f=1/86400 if u.startswith('s') else 1/1440 if u.startswith('mi') else 1/24 if u.startswith('h') else 30.4 if u.startswith('mo') else 1 if u.startswith('d') else 7 if u.startswith('w') else 365
  return round(n*f,2)
def walk(o,key):
  if isinstance(o,dict):
    for k,v in o.items():
      if k==key:yield v
      yield from walk(v,key)
  elif isinstance(o,list):
    for v in o:yield from walk(v,key)
def yt(q,shorts=False,n=20):
  sp='&sp=EgQQARgB' if shorts else ''  # sp: type video (+ short duration when shorts)
  url='https://www.youtube.com/results?search_query='+urllib.parse.quote(q)+sp
  h=get(url);m=re.search(r'var ytInitialData = (\{.*?\});</script>',h,re.S)
  out=[]
  if m:
    d=json.loads(m.group(1))
    for v in walk(d,'videoRenderer'):
      t=''.join(r.get('text','') for r in v.get('title',{}).get('runs',[]))
      views=v.get('viewCountText',{}).get('simpleText') or ''.join(r.get('text','') for r in v.get('viewCountText',{}).get('runs',[]))
      pub=v.get('publishedTimeText',{}).get('simpleText');ln=v.get('lengthText',{}).get('simpleText')
      ch=''.join(r.get('text','') for r in v.get('ownerText',{}).get('runs',[]))
      out.append({'title':t,'channel':ch,'views':num(views),'published':pub,'age_days':age_days(pub),'length':ln,'id':v.get('videoId')})
    for v in walk(d,'shortsLockupViewModel'):
      try:
        t=v['overlayMetadata']['primaryText']['content'];views=v['overlayMetadata'].get('secondaryText',{}).get('content')
        if not views:
          mm=re.search(r',\s*([\d.,]+[KkMm]?)\s+views?',v.get('accessibilityText',''));views=mm.group(1) if mm else None
        vid=v.get('onTap',{}).get('innertubeCommand',{}).get('reelWatchEndpoint',{}).get('videoId')
        out.append({'title':t,'channel':None,'views':num(views),'published':None,'age_days':None,'length':'short','id':vid})
      except Exception:pass
  for r in out:
    r['views_per_day']=round(r['views']/max(r['age_days'],.5)) if r.get('views') and r.get('age_days') else None
  return {'source':'youtube_search','query':q,'url':url,'fetched_at':now(),'reliability':'high (platform data, public counts)','results':out[:n]}
def suggest(seed,expand=False):
  qs=[seed]+([f'{seed} {c}' for c in string.ascii_lowercase] if expand else [])
  res={}
  for q in qs:
    try:
      j=json.loads(get('https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&q='+urllib.parse.quote(q)))
      res[q]=j[1]
    except Exception as e:res[q]=None
  return {'source':'youtube_autocomplete','seed':seed,'fetched_at':now(),'reliability':'medium (shows queries people type; no volume numbers)','suggestions':res}
def channel_shorts(cid='UChQeQX9VWaTVaoPsgElr7_Q'):
  """Public view counts of our own Shorts (free performance snapshot; YouTube only)."""
  url=f'https://www.youtube.com/channel/{cid}/shorts';h=get(url);m=re.search(r'var ytInitialData = (\{.*?\});</script>',h,re.S);out=[]
  for v in walk(json.loads(m.group(1)),'shortsLockupViewModel'):
    vid=v.get('onTap',{}).get('innertubeCommand',{}).get('reelWatchEndpoint',{}).get('videoId')
    mm=re.search(r'^(.*),\s*([\d.,]+[KkMm]?|No)\s+views?',v.get('accessibilityText',''))
    out.append({'id':vid,'title':mm.group(1) if mm else None,'views':(0 if mm and mm.group(2)=='No' else num(mm.group(2))) if mm else None})
  return {'source':'youtube_channel_shorts','url':url,'fetched_at':now(),'reliability':'high (public counts, rounded above 1K)','videos':out}
def trends(geo='US'):
  x=get(f'https://trends.google.com/trending/rss?geo={geo}')
  items=re.findall(r'<item>.*?<title>(.*?)</title>.*?<ht:approx_traffic>(.*?)</ht:approx_traffic>.*?<pubDate>(.*?)</pubDate>',x,re.S)
  return {'source':'google_trends_rss','geo':geo,'fetched_at':now(),'reliability':'high for relative daily interest; general audience, not niche','items':[{'query':a,'traffic':b,'date':c} for a,b,c in items]}
if __name__=='__main__':
  a=sys.argv[1:];cmd=a[0]
  n=int(a[a.index('--n')+1]) if '--n' in a else 20
  if cmd=='yt':r=yt(a[1],'--shorts' in a,n)
  elif cmd=='suggest':r=suggest(a[1],'--expand' in a)
  elif cmd=='channel':r=channel_shorts()
  elif cmd=='trends':r=trends(a[1] if len(a)>1 else 'US')
  print(json.dumps(r,indent=1,ensure_ascii=False))
