import json
YT=lambda q,note:{"url":"https://www.youtube.com/results?search_query="+q.replace(' ','+'),"outlet":"YouTube search (comp.py)","type":"youtube_search","reliability":"high","age_days":0,"note":note}
AC=lambda seed,note:{"url":f"suggestqueries.google.com (ds=yt) seed={seed}","outlet":"YouTube autocomplete","type":"youtube_autocomplete","reliability":"medium","age_days":0,"note":note}
N=lambda url,outlet,age,rel="high",note="":{"url":url,"outlet":outlet,"type":"news","reliability":rel,"age_days":age,"note":note}
def C(topic,bucket,trend,sc,why,src,risk,psy,vis,facts,used=False,gap="",dem="",comp=""):
  k=["audienceDemand","contentGap","trendMomentum","retentionPotential","commentPotential","sharePotential","visualPotential","timingAdvantage"]
  r=["saturation","declining_interest","factual_uncertainty","production_complexity","asset_availability","copyright","misleading","short_lifespan","celebrity_dependence"]
  return {"topic":topic,"audience":"18-23","bucket":bucket,"trend_direction":trend,"scores":dict(zip(k,sc)),"score_reasons":why,"sources":src,
   "risks":dict(zip(r,risk)),"psychology":dict(zip(["stop","watch","comment","save","share"],psy)),"visual_concept":vis,"publishing_window":"today-3 days",
   "production_complexity":risk[3],"facts_verified_2plus":facts,"used_before":used,"content_gap":gap,"unmet_demand_evidence":dem,"competitor_performance":comp}
S=lambda t,why:{"topic":t,"audience":"18-23","bucket":"-","status_note":"screened out at discovery: "+why,"scores":{},"sources":[],"screened":True}
c=[]
D='2026-12-31'
# 1 Colorado + California AI-decision rights
c.append(C("AI decision rights start 1 Jan 2027: Colorado SB 26-189 - before AI helps decide on your job application (also college, apartment, loan, insurance, health care) you must be told; rejected -> plain-language explanation of the AI's role within 30 days + you can correct wrong data + ask for human review (where commercially reasonable); California CCPA ADMT rules same day - pre-use notice, opt out or appeal to a human who can change the decision, ask how the tool affected you; twist: only those states, no right to sue (attorney general only)","validated","law starts tomorrow; DOJ dropped its suit 23 Dec; local TV 1 d ago",
 [84,88,80,78,82,84,72,95],
 "Demand: comp 'ai rejected my job application' -> 'How AI broke the job search' 128k in 12 h, Damon Cassidy 'AI Hiring Has Completely BACKFIRED' 2.40M in 2 w, Silicon Money 2.39M in 1 mo; 'new laws january 1 2027' -> 19 videos <14 d, 8 >100k (ABC7 354k) = people search for new-year laws right now; autocomplete 'ai job' -> 'ai job application', 'ai job interview'. Gap: 'colorado ai hiring law' -> 3 videos <14 d, max 53 views (KKTV news clip); 'did ai reject me' 1 recent video; nobody tells young job seekers what they can ask for from tomorrow. Momentum: starts 1 Jan, DOJ dismissal 23 Dec, guides updated 24-29 Dec. Retention: 3 concrete rights + twist. Comments: 'have you been auto-rejected?' Share: send to the friend job hunting. Visual: a printed application gets a REJECTED stamp, then a sealed 'explanation' envelope and a human review. Timing: perfect (tomorrow).",
 [N("https://www.aicompliancecenter.org/news/colorado-admt-act-2027/","AI Compliance Center",0,"medium","notice; explanation within 30 days of adverse decision; correction; meaningful human review to extent commercially reasonable; sectors education/employment/housing/lending/insurance/health/government; AG only; 60-day cure to 2030; AG rules 14 Jan, no enforcement first 3 months"),
  N("https://noticeprep.com/guides/colorado-ai-law-hiring-software","NoticePrep",2,"medium","30-day explanation; human review with authority to override; deadlines 10/15/30/45 days; no small-business exemption; no private right of action"),
  N("https://www.littler.com/news-analysis/asap/colorado-amends-its-artificial-intelligence-law-substantially-reducing","Littler (law firm)",230,"high","effective 1 Jan 2027: clear notice, plain-language explanation within 30 days, correction, human review if commercially reasonable, AG only, up to $20k per violation"),
  N("https://i10x.ai/news/doj-drops-colorado-ai-lawsuit-sb26-189-compliance","i10x",6,"medium","DOJ voluntarily dismissed suit 23 Dec; seven sectors; 30-day explanation; human review; no private right of action"),
  N("https://hirescoot.com/blog/colorado-ai-hiring-rule-job-seekers","Hirescoot",4,"medium","job-seeker guide; explanation, correction, human review; no right to refuse tool, no right to sue"),
  N("https://s90.com/insights/ccpa-automated-decision-making-rules-2027","s90",0,"medium","California ADMT duties from 1 Jan 2027: pre-use notice, opt-out, access (how ADMT affected the decision); significant decisions incl. employment and education"),
  N("https://complylayer.com/guides/california-ccpa-admt-regulations","ComplyLayer",95,"medium","from 1 Jan 2027 incl. ADMT already in use; opt-out unless exception; human appeal exception = appeal to a human reviewer with authority to change the decision"),
  N("https://www.moring.ai/learn/ai-laws-january-2027/","Moring",2,"medium","list of AI laws 1 Jan 2027 (Colorado SB 26-189, CCPA ADMT, WA/OR/CT companion laws)"),
  YT("ai rejected my job application","4 <14d, 2 >100k (Christophe 128k/12h, Damon Cassidy 2.40M)"),YT("colorado ai hiring law","3 <14d, max 53"),YT("new laws january 1 2027","19 <14d, 8 >100k"),AC("ai job","ai job application / ai job interview / ai job search")],
 [20,10,15,45,50,5,20,30,0],[86,80,82,85,88],"Printed CV on the desk + laptop applicant portal; an ink stamp slams REJECTED, the paper folds into an envelope 'Why?', a human hand-shaped... (see brief)",True,False,
 "No video explains the new rights for job seekers; only a 53-view local news clip","2.4M-view AI-hiring rants + new-year-laws videos 8x >100k","CNN/local TV clips only for laws; rants without solutions for AI hiring"))
# 2 companion chatbot laws
c.append(C("AI companion laws start 1 Jan 2027: Washington HB 2225 - companion bots must say they are AI at the start and every 3 hours (hourly for under-18s), self-harm protocol, no manipulative engagement for minors; Oregon SB 1546 and Connecticut SB 5 similar; twist: lawsuits possible (WA consumer protection, OR $1,000 per violation)","validated","starts tomorrow; local TV 1 d ago",
 [62,82,72,70,78,70,70,92],
 "Demand: 'ai girlfriend law' recent max 310 but evergreen AI-companion videos median 160.6k (60 Minutes 2.5M); 'character ai new law' 5 <14 d, max 25.4k. Gap: 'ai companion chatbot law' 2 <14 d, max 199. Momentum: starts tomorrow. Retention ok. Comment high (companion debate). Risk: sensitive (self-harm), minors angle; Oregon details only from Moring summary (1 source) -> facts only WA verified in 2+.",
 [N("https://www.fisherphillips.com/en/insights/insights/controlling-companion-chatbots-washingtons-new-law","Fisher Phillips",200,"high","effective 1 Jan 2027; disclose at start and every 3 h (1 h minors); self-harm; no manipulative techniques for minors"),
  N("https://www.hunton.com/privacy-and-cybersecurity-law-blog/washington-state-enacts-law-regulating-ai-companion-chatbots-with-private-right-of-action","Hunton",200,"high","private right of action"),
  N("https://www.moring.ai/learn/ai-laws-january-2027/","Moring",2,"medium","OR SB 1546 $1,000 per violation; CT SB 5"),
  YT("ai companion chatbot law","2 <14d, max 199"),YT("character ai new law","5 <14d, max 25.4k")],
 [25,15,30,45,50,5,25,30,0],[78,70,80,55,72],"Phone with a companion chat; an hourglass that flips every 3 hours and a banner 'I'm an AI'",False))
# 3 Alexandr Wang
c.append(C("Meta's AI chief Alexandr Wang leaked audio (NYT, summer retreat): 'Humans are so stupid. AI is definitely going to be better at building businesses than humans'; apologised 29 Dec ('totally dumb and wrong'); slur in recording","emerging","leaked 29 Dec, 16 outlets, videos 5-18 h old",
 [80,55,90,62,90,72,50,85],
 "Demand: 'alexandr wang humans stupid' 20 videos <14 d, CNN 145k in 7 h, Firstpost 70k/18 h, Channel 4 44k/8 h. Gap: saturated by news outlets (20/20 recent), 'meta ai chief apology' median 413. Changes nothing users use; celebrity-dependent; slur makes it hard to show. Comments very high.",
 [N("https://decrypt.co/385846/meta-ai-chief-apologizes-leaked-audio-reveals","Decrypt",1,"high","quotes + apology"),N("https://www.engadget.com/2359570/meta-ai-chief-says-humans-are-so-stupid-in-leaked-comments/","Engadget",1,"high","leaked comments"),N("https://www.sfchronicle.com/tech/article/meta-ai-alexandr-wang-22602056.php","SF Chronicle",1,"high","apology"),
  YT("alexandr wang humans stupid","20 <14d, CNN 145k/7h")],
 [70,30,10,40,60,10,40,75,90],[85,65,90,30,70],"Paper quote on the desk + microphone",True))
# 4 Gemini code stolen
c.append(C("Hacker stole code for Google's Gemini 4 Hydrogen and Carbon from a test environment (24-25 Dec) via employee credential; Google filed an 8-K, no sign customer/training data accessed; FBI reportedly investigating","emerging","disclosed 29 Dec; BBC 787k in 6 h",
 [78,40,88,58,60,55,55,75],
 "Demand: 'gemini code stolen' 20 <14 d, BBC 787k/6 h, Bloomberg 289k, ABC 94k. Gap: saturated by big news channels. Relevance: no change for users ('your data was not taken').",
 [N("https://riorundown.substack.com/p/ai-news-dec-30-2026-ai-security-governance","Rio Rundown",1,"medium","details"),N("https://aienews.org/digest/2026-12-30/","AIE News digest",1,"medium","8-K, FBI"),YT("gemini code stolen","20 <14d, BBC 787k")],
 [75,30,20,45,50,5,30,70,10],[70,60,50,25,50],"Laptop + vault",True))
# 5 iPhone price
c.append(C("Your next iPhone may cost more because of AI: Samsung reportedly asked Apple to pay 30% more for memory (Seoul Economic Daily), mobile DRAM forecast +13-21% in Q1 2027 (Sigmaintell) as AI data centres eat memory","emerging","report 30 Dec",
 [82,45,70,72,74,76,70,60],
 "Demand: 'iphone price increase 2027' median 60k, Beebom 344k/11 d, TAC 123k/7 d. Gap: covered a lot by Apple channels. Facts: reported/forecast only (Digital Trends cites one Korean report + one research firm) -> factual risk high, can't state a price rise.",
 [N("https://www.digitaltrends.com/computing/iphone-and-macbook-prices-could-rise-as-apple-faces-30-higher-ram-costs/","Digital Trends",1,"high","reportedly 30%; forecasts"),N("https://appleinsider.com/articles/26/09/16/dram-pricing-will-mean-more-iphone-price-hikes-in-2027-no-relief-through-2028","AppleInsider",106,"high","older forecast"),YT("iphone price increase 2027","8 <14d, 3 >100k")],
 [55,20,65,40,50,5,55,40,0],[80,70,75,40,70],"Phone + memory chips",False))
# 6 UKG Gen Z quit
c.append(C("UKG/Workplace Intelligence survey (7,400 frontline workers, 10 countries): 58% of Gen Z frontline workers at companies using AI plan to quit because AI made their job worse; 91% of execs think AI makes frontline jobs easier; 59% never asked","validated","published 7 Dec; re-covered 29-30 Dec (The Hill)",
 [70,62,55,70,78,72,62,50],
 "Demand: 'gen z quit job ai' median 71k (Casey Simpson 273k/4 d). Gap: 2 recent, none on the survey. Momentum: 24 days old. Caveat: vendor survey (UKG sells workforce AI), intention not quitting.",
 [N("https://www.ukg.com/company/newsroom/ais-productivity-paradox-58-gen-z-frontline-workers-plan-quit-ukg-finds","UKG newsroom",24,"medium","figures, fieldwork Aug-Oct"),N("https://newsweek.com/gen-z-workers-are-ready-to-quit-over-ai-12758168","Newsweek",24,"high","figures"),N("https://www.hcamag.com/ca/specialization/employee-engagement/ai-is-pushing-gen-z-frontline-workers-to-quit-report/600300","HCAMag",20,"medium","figures"),YT("gen z quit job ai","2 <14d, 1 >100k")],
 [40,35,15,40,50,5,35,40,0],[72,65,80,40,70],"Work apron + name badge + phone",True))
# 7 Spotify AI artists drop
c.append(C("Spotify's 18 biggest AI artists lost ~66-68% of monthly listeners June-Dec as Spotify curbs AI spam","emerging","30 Dec",
 [72,50,60,60,66,60,62,50],"Overlaps 30 Dec slot 2 (AI music filter) - same audience angle the day after; figures 66% vs 68% disagree between sources.",
 [N("https://soullessmusic.com/articles/biggest-ai-artists-december-2026","Soulless Music",2,"low","68%"),N("https://aienews.org/digest/2026-12-30/","AIE News (Analytics India Magazine)",1,"medium","66%"),YT("spotify ai artists","1 <14d, 1 >100k")],
 [50,30,70,40,40,10,40,50,0],[60,55,60,30,50],"",False))
# 8 Claude 30-day retention
c.append(C("Claude Opus 5.6: Anthropic keeps prompts/responses 30 days by default, even for zero-data-retention business customers","emerging","22-30 Dec",
 [40,70,50,50,50,45,45,50],"Business/API customers mainly; demand tiny ('claude data retention 30 days' max 113).",
 [N("https://aienews.org/digest/2026-12-30/","AIE News (The Decoder/TNW)",1,"medium",""),YT("claude data retention 30 days","6 <14d, max 113")],
 [30,30,40,40,50,5,30,50,0],[45,40,45,30,30],"",False))
# 9 Meta Muse bans
c.append(C("Users say Meta disabled their Instagram/Facebook accounts shortly after Meta's own Muse agent posted for them (4 cases, 1 lawsuit); cause unproven, Meta silent","experimental","Nov-23 Dec",
 [62,72,55,64,74,66,62,55],"Only anecdotes (4 cases) aggregated by one site; cause unproven -> misleading risk high.",
 [N("https://vibegraveyard.ai/story/meta-accounts-disabled-after-muse-agent-access/","Vibe Graveyard",6,"low","4 cases"),YT("meta muse account banned","5 <14d, max 23.7k")],
 [30,30,75,45,50,5,65,50,0],[70,60,70,30,60],"",False))
# 10 Suleyman predictions
c.append(C("Microsoft AI chief Mustafa Suleyman's 15 predictions for 2027: token tax on AI, most computer work automated by August","experimental","29 Dec",
 [55,60,60,55,70,55,45,60],"Predictions/opinion, not a change; David Shapiro 39k/12 h.",
 [N("https://artificiallyintimidating.com/p/ai-brief-december-30-2026","Context Window",1,"medium",""),YT("token tax suleyman","5 <14d, max 39k")],
 [40,30,50,40,50,5,40,50,70],[60,50,70,25,45],"",False))
# 11 Grok 4.8 leak
c.append(C("Grok 4.8 code hints / beta announced","emerging","1-2 d",[62,40,72,45,50,40,40,40],"Leaks and hype, saturated (17 <14 d).",
 [N("https://forklog.com/en/musk-revises-grok-4-8-plans-announces-beta-version/","ForkLog",3,"medium",""),YT("grok 4.8","17 <14d")],[70,30,60,40,50,5,50,60,40],[50,45,50,20,30],"",False))
# 12 1X NEO deliveries
c.append(C("1X NEO home robot starts deliveries (friends & family, Bay Area), $20,000 or $499/month","emerging","29 Dec",[60,45,65,62,62,60,80,55],"$20k robot - not a young-adult purchase.",
 [N("https://riorundown.substack.com/p/ai-news-dec-30-2026-ai-security-governance","Rio Rundown (Interesting Engineering)",1,"medium",""),YT("1x neo robot","6 <14d, 1 >100k")],[50,30,30,60,50,5,30,50,0],[70,60,55,25,50],"",False))
# 13 Pixel Camera Coach shut
c.append(C("Google removes Pixel's AI Camera Coach in January (low use)","emerging","30 Dec",[30,60,50,40,40,35,55,50],"Pixel-only, tiny demand (max 57 views).",
 [N("https://aienews.org/digest/2026-12-30/","AIE News (The Verge/Mashable)",1,"medium",""),YT("pixel camera coach","1 <14d, max 57")],[20,40,40,40,50,5,30,50,0],[40,35,30,20,25],"",False))
# 14 Gemini offline
c.append(C("Gemini may work offline on Android (code hints)","emerging","30 Dec",[50,55,45,50,50,45,55,40],"Rumour from one site.",
 [N("https://aienews.org/digest/2026-12-30/","AIE News (ProPakistani)",1,"low",""),YT("gemini offline","5 <14d")],[40,30,75,40,50,5,50,40,0],[50,40,40,25,30],"",False))
# 15 AI laws general
c.append(C("Every new AI law on 1 Jan 2027 (list: CO, CA ADMT, CA SB 951 layoffs, AB 1609 talk to a human, WA/OR/CT companions, NY RAISE)","validated","tomorrow",[78,70,78,55,60,62,55,92],
 "Same story as #1 but as a list - too many items for 30 s; merged into #1 (kept separate for ranking).",
 [N("https://www.moring.ai/learn/ai-laws-january-2027/","Moring",2,"medium",""),N("https://www.aiaffairs.com/government/four-us-states-ai-laws-january-2027/","AI Affairs",3,"medium","4 states"),YT("new laws january 1 2027","19 <14d, 8 >100k")],[35,10,35,45,50,5,30,40,0],[70,55,60,60,60],"",False))
# 16 California AB 1609
c.append(C("California AB 1609 (1 Jan 2027): big companies must let you reach a human, chatbots can't pretend to be human","validated","tomorrow",[60,75,65,60,62,62,62,85],"Only one summary source (Moring) found for AB 1609 details -> not verified 2+.",
 [N("https://www.moring.ai/learn/ai-laws-january-2027/","Moring",2,"medium","")],[30,10,60,40,50,5,40,40,0],[60,50,60,40,55],"",False))
# 17 Havana fake videos
c.append(C("AI fake videos after US strikes on Havana (NewsGuard: AI crowd video >1M views)","emerging","28-29 Dec",[80,50,85,60,70,70,55,70],"War/political conflict - sensitive; heavy news saturation; political risk.",
 [N("https://artificiallyintimidating.com/p/ai-brief-december-30-2026","Context Window (Guardian)",1,"medium",""),YT("ai fake videos cuba","20 <14d")],[75,30,40,45,50,40,50,60,0],[70,60,70,30,60],"",False))
# 18 AI Mode / Docs off etc (older)
c.append(C("How to turn off Gemini pop-ups in Google Docs","validated","guide 30 Dec but feature from June",[55,40,30,50,40,55,50,30],"Old (June) - TechCrunch guide re-circulating; low momentum.",
 [N("https://techcrunch.com/2026/06/18/how-to-turn-off-ai-in-your-google-docs/","TechCrunch",196,"high",""),N("https://www.eweek.com/news/turn-off-gemini-google-docs/","eWeek",190,"medium","")],[50,50,20,40,50,5,20,40,0],[50,50,40,70,50],"",True))
# 19 Delhi HC ChatGPT exam
c.append(C("Delhi High Court: using ChatGPT in an exam is 'unfair means'","validated","Dec",[55,55,45,55,65,55,50,40],"India-only ruling; date unclear.",
 [N("https://www.theeducationuniverse.com/education/used-chatgpt-during-an-exam-delhi-high-court-says-ai-assistance-amounts-to-unfair-means","The Education Universe",20,"low","")],[40,30,50,40,50,5,30,40,0],[55,50,60,30,40],"",False))
old=json.load(open('/home/claude/videos-repo/engine/data/cycles/2026-12-30/candidates.json'))
old=[x for x in old if not x.get('screened')]
def find(p): return [x for x in old if x['topic'].startswith(p)][0]
for p in ["UK graduate job ads","Paradox Interactive","Codex can now build","Claude builds custom phone","Stanford HAI survey","Claude Opus 5.6 silently"]:
  try: x=json.loads(json.dumps(find(p)))
  except IndexError: continue
  for k in ['trendMomentum','timingAdvantage']: x['scores'][k]=max(0,x['scores'][k]-8)
  for s in x['sources']:
    if isinstance(s.get('age_days'),(int,float)): s['age_days']+=1
  x['score_reasons']='[carried from 2026-12-30 cycle; momentum/timing -8, no newer coverage found] '+x['score_reasons'];c.append(x)
for p in ["PlayStation's new global","AI music filter"]:
  x=json.loads(json.dumps(find(p)));x['used_before']=True;x['score_reasons']='[USED 30 Dec] '+x['score_reasons'];c.append(x)
for t,w in [("Oracle borrows up to $16bn for OpenAI chips","finance - excluded by audience rule"),("Five AI CEOs to testify 9 Feb 2027","weeks away, policy"),
 ("NY RAISE Act starts 1 Jan","applies to frontier developers only"),("Illinois frontier-model safety protocols 1 Jan","developers only"),("California toy chatbot ban (4 years) 1 Jan","children's toys, not 18-23"),
 ("Colorado HB 26-1139 / Georgia / Minnesota AI care-denial rules","health insurance - narrow"),("California SB 951 AI layoff notices","employers; overlaps #1"),
 ("Claude Desktop device test deleted (<10% accounts)","used 29 Dec slot 1"),("Anthropic cut off SpaceX/xAI from Claude","company feud, not user change; older reports conflict"),
 ("Meta Muse Glimmer 1.5 on AMD","developer/hardware"),("PyTorch index_select 119x on AMD","developer"),("AWS AI chip reservations excluded from discounts","enterprise"),
 ("Hugging Face co-founder startup $12.9B Nvidia buyout","funding, unverified"),("Entrust buys PlainID","corporate"),("Telegram TinyASR open source","developer library"),
 ("Moore Threads S180 GPU","China hardware"),("Hyundai/Boston Dynamics Atlas 98%","factory robots"),("Oxford AI heart CT tool","medical research"),
 ("Korea University depression MRI model","medical research"),("Delhi HC sets aside AI-written Akasa Air ruling","legal, India"),("AI-assisted Langlands proof claim","maths, unverified"),
 ("OPPO Reno17 AI editing (India 7 Jan)","phone launch, ads-like"),("Dell XPS Googlebook review","product review"),("Tesla FSD V15.2 Grok voice","cars"),
 ("Higgsfield MCP 3.0 Roblox/anime in Claude","niche creator tool, 1 source"),("Parents using AI for chores (LA Times)","not this audience"),("ChatGPT dots meeting notes","Business/Enterprise only"),
 ("Gemini Tasks free in 190 countries","2 Dec - stale, Gemini Agent used 15 Dec"),("Gemini computer use free on Mac","15 Dec - stale, overlaps Skydive 16 Dec"),
 ("UP TGT-PGT AI question paper protest","India local exam"),("Google Maps Timeline viral videos","no 2 current sources found"),("Apple memory cost Mac prices","duplicate of #5"),
 ("South Korea frontier AI plan KRW 4.6T","foreign policy"),("Pakistan NADRA rejects AI-edited ID photos","local"),("ChatGPT student discount ended","no current news, overlaps 12 Dec"),
 ("YouTube AI age estimation","autocomplete only, no news this week (comp: 0 videos <14 d)"),("Instagram AI opt-out","no news this week (1 video <14 d, 23 views)")]:
  c.append(S(t,w))
json.dump(c,open('/home/claude/videos-repo/engine/data/cycles/2026-12-31/candidates.json','w'),indent=1,ensure_ascii=False)
print(len(c),sum(1 for x in c if x.get('screened')))
