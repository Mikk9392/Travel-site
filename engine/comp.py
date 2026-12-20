"""Competitor/content-gap summary for a query: python3 comp.py "<q>" [...]. Uses collect.yt; writes raw JSON to data/cycles/<date>/raw."""
import sys,json,os,statistics,datetime,re,time
import collect
day=datetime.date.today().isoformat();R=f'data/cycles/{day}/raw';os.makedirs(R,exist_ok=True)
for q in sys.argv[1:]:
  try:d=collect.yt(q,n=20)
  except Exception as e:print(q,'ERR',e);continue
  json.dump(d,open(f"{R}/yt_{re.sub(r'[^a-z0-9]+','_',q.lower())}.json",'w'),indent=1)
  rs=[r for r in d['results'] if r.get('views') is not None]
  rec=[r for r in rs if r.get('age_days') is not None and r['age_days']<=14]
  top=sorted(rs,key=lambda r:-(r['views_per_day'] or 0))[:3]
  print(json.dumps({'q':q,'n':len(rs),'recent14d':len(rec),'recent_max_views':max([r['views'] for r in rec],default=0),'recent_over_100k':sum(r['views']>=1e5 for r in rec),
   'median_views':int(statistics.median([r['views'] for r in rs])) if rs else 0,'top_by_vpd':[(r['title'][:60],r['channel'][:20] if r['channel'] else None,r['views'],r['published']) for r in top]},ensure_ascii=False))
  time.sleep(1.5)
