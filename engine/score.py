"""Opportunity scoring, evidence validation, ranking and report.
  python3 score.py data/cycles/<date>/candidates.json    -> ranked.json + report.md next to it
Candidate format (one object per topic) - see README. Scores 0-100 per dimension, each with a one-line reason.
Missing dimension -> candidate is PROVISIONAL (never silently 0)."""
import json,sys,os,math,datetime
CFG=json.load(open(os.path.join(os.path.dirname(__file__),'config.json')))
DIMS=list(CFG['weights'])
def calculate_opportunity_score(scores,weights=None):
  w=weights or CFG['weights'];tot=0
  for k,wt in w.items():
    v=scores.get(k)
    if not isinstance(v,(int,float)) or math.isnan(v):raise ValueError(f'Missing score: {k}')
    tot+=max(0,min(100,v))*wt
  return round(tot,1)
REL={'high':1.0,'medium':.7,'low':.4}
def confidence(c):
  """Evidence confidence 0-100: independent sources, their reliability, recency, platform data present, facts verified."""
  src=c.get('sources',[]);
  if not src:return 0
  rel=sum(REL.get(s.get('reliability','low'),.4) for s in src)
  indep=len({s.get('outlet') or s.get('url','')[:40] for s in src})
  recent=sum(1 for s in src if (s.get('age_days') or 99)<=7)
  plat=any(s.get('type') in ('youtube_search','youtube_autocomplete','google_trends_rss','own_analytics') for s in src)
  v=min(40,rel*10)+min(20,indep*5)+min(15,recent*5)+(15 if plat else 0)+(10 if c.get('facts_verified_2plus') else 0)
  return round(min(100,v))
def risk(c):
  r=c.get('risks',{});keys=['saturation','declining_interest','factual_uncertainty','production_complexity','asset_availability','copyright','misleading','short_lifespan','celebrity_dependence']
  vals=[r.get(k) for k in keys if isinstance(r.get(k),(int,float))]
  return round(max(vals)) if vals else None
def run(path):
  allc=json.load(open(path));cands=[c for c in allc if not c.get('screened')];out=[]
  for c in cands:
    sc=c.get('scores',{});miss=[d for d in DIMS if not isinstance(sc.get(d),(int,float))]
    c['status']='provisional' if miss else 'scored';c['missing']=miss
    c['opportunity']=None if miss else calculate_opportunity_score(sc)
    c['confidence']=confidence(c);c['max_risk']=risk(c)
    c['eligible']=bool(not miss and c['opportunity']>=CFG['thresholds']['min_score_to_produce'] and c['confidence']>=CFG['thresholds']['min_confidence_to_produce'] and (c['max_risk'] or 0)<=CFG['thresholds']['max_saturation_risk'] and not c.get('used_before'))
    out.append(c)
  scored=sorted([c for c in out if c['status']=='scored'],key=lambda c:(c['eligible'],c['opportunity']*0.8+c['confidence']*0.2),reverse=True)
  prov=[c for c in out if c['status']!='scored']
  for i,c in enumerate(scored):c['rank']=i+1
  d=os.path.dirname(path);json.dump(scored+prov,open(os.path.join(d,'ranked.json'),'w'),indent=1,ensure_ascii=False)
  L=[f"# Opportunity ranking – {os.path.basename(d)}",f"Weights v{CFG['version']}: "+', '.join(f'{k} {v}' for k,v in CFG['weights'].items()),'',
     '| # | Topic | Bucket | Score | Confidence | Max risk | Trend | Eligible |','|---|---|---|---|---|---|---|---|']
  for c in scored[:10]:L.append(f"| {c['rank']} | {c['topic']} | {c.get('bucket','?')} | {c['opportunity']} | {c['confidence']} | {c['max_risk']} | {c.get('trend_direction','?')} | {'yes' if c['eligible'] else 'no'} |")
  if prov:L+=['','Provisional (missing data): '+'; '.join(f"{c['topic']} (missing {', '.join(c['missing'])})" for c in prov)]
  L.append('');L.append(f'Discovered: {len(allc)} (screened out early: {len(allc)-len(cands)}) · fully scored: {len(scored)} · eligible: {sum(c["eligible"] for c in scored)}')
  open(os.path.join(d,'report.md'),'w').write('\n'.join(L)+'\n');print('\n'.join(L))
if __name__=='__main__':run(sys.argv[1])
