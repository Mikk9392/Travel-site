"""Performance tracking + weight learning.
  python3 learn.py add '<json>'   append one published video (platform, published_at, topic, cycle, opportunity, scores{}, duration_s, hook, metrics{views_1h,views_24h,views_7d,views_30d,avg_watch_s,avg_pct_viewed,completion,likes,comments,shares,saves,follows})
  python3 learn.py update <post_key> '<metrics json>'   merge new metrics into an existing record (key = platform:post_id)
  python3 learn.py snapshot  -> free YouTube view snapshot for all our Shorts (run in every slot run)
  python3 learn.py fit   -> proposes new weights (written to config.json only with --apply), logs to data/weights_history.json
Rules: only real metrics (null = unavailable, never 0); outcome = log(views_24h / channel median views_24h) per platform, so platform and channel growth are separated;
a video counts only with outcome present; needs config.learning.min_videos; each update moves a weight at most max_relative_change_per_update; weights stay in bounds and sum to 1.
Execution quality (qa_issues, publish_hour) is stored so topic effects can later be separated from execution/time effects."""
import json,sys,os,math,statistics,datetime
B=os.path.dirname(os.path.abspath(__file__));P=os.path.join(B,'data','performance.jsonl');CF=os.path.join(B,'config.json');H=os.path.join(B,'data','weights_history.json')
def load():return [json.loads(l) for l in open(P)] if os.path.exists(P) else []
def save(rs):open(P,'w').write(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rs))
def corr(x,y):
  mx,my=statistics.mean(x),statistics.mean(y);sx=math.sqrt(sum((a-mx)**2 for a in x));sy=math.sqrt(sum((b-my)**2 for b in y))
  return 0 if sx==0 or sy==0 else sum((a-mx)*(b-my) for a,b in zip(x,y))/(sx*sy)
def fit(apply=False):
  cfg=json.load(open(CF));rs=[r for r in load() if r.get('scores') and (r.get('metrics') or {}).get('views_24h')]
  by={}
  for r in rs:by.setdefault(r['platform'],[]).append(r['metrics']['views_24h'])
  med={p:statistics.median(v) for p,v in by.items()}
  for r in rs:r['outcome']=math.log(max(1,r['metrics']['views_24h'])/max(1,med[r['platform']]))
  n=len(rs);need=cfg['learning']['min_videos']
  if n<need:print(f'Only {n} videos with real 24h views (need {need}). Weights unchanged.');return
  w=cfg['weights'];lr=cfg['learning']['learning_rate'];mx=cfg['learning']['max_relative_change_per_update'];lo,hi=cfg['weight_bounds']['min'],cfg['weight_bounds']['max']
  shrink=n/(n+20)  # more data -> trust correlations more
  rep={};nw={}
  for k in w:
    c=corr([r['scores'][k] for r in rs],[r['outcome'] for r in rs]);rep[k]=round(c,3)
    nw[k]=min(hi,max(lo,w[k]*(1+max(-mx,min(mx,lr*c*shrink)))))
  s=sum(nw.values());nw={k:round(v/s,4) for k,v in nw.items()}
  print('n',n,'correlations',rep);print('proposed',nw)
  hist=json.load(open(H)) if os.path.exists(H) else []
  hist.append({'at':datetime.datetime.utcnow().isoformat(timespec='seconds'),'n':n,'correlations':rep,'old':w,'new':nw,'applied':apply});json.dump(hist,open(H,'w'),indent=1)
  if apply:cfg['weights']=nw;cfg['version']+=1;json.dump(cfg,open(CF,'w'),indent=1)
def snapshot():
  """Fetch public YouTube views of our Shorts, append to every YOUTUBE record, derive views_24h/7d/30d from the snapshot nearest each age (tolerance 24h±8h, 7d±1d, 30d±3d)."""
  import collect
  snap=collect.channel_shorts();V={v['id']:v['views'] for v in snap['videos']};rs=load()
  def hrs(a,b):return (datetime.datetime.fromisoformat(a)-datetime.datetime.fromisoformat(b)).total_seconds()/3600
  for r in rs:
    if r['platform']!='YOUTUBE' or r.get('post_id') not in V:continue
    m=r.get('metrics') or {};r['metrics']=m;m.setdefault('views_snapshots',[]).append({'at':snap['fetched_at'],'views':V[r['post_id']]})
    for key,target,tol in (('views_24h',24,8),('views_7d',168,24),('views_30d',720,72)):
      best=min(m['views_snapshots'],key=lambda x:abs(hrs(x['at'],r['published_at'])-target))
      if abs(hrs(best['at'],r['published_at'])-target)<=tol and best['views'] is not None:m[key]=best['views']
  save(rs);print('snapshot',snap['fetched_at'],len(V),'videos')
if __name__=='__main__':
  a=sys.argv[1:]
  if a[0]=='add':rs=load();rs.append(json.loads(a[1]));save(rs)
  elif a[0]=='update':
    rs=load();k=a[1];m=json.loads(a[2])
    for r in rs:
      if f"{r['platform']}:{r.get('post_id')}"==k:r.setdefault('metrics',{}).update(m)
    save(rs)
  elif a[0]=='fit':fit('--apply' in a)
  elif a[0]=='snapshot':snapshot()
