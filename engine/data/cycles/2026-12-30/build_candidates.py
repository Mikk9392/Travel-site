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
c=[]
# ---------------- NEW today ----------------
c.append(C("PlayStation's new global privacy policy (Version 10, in effect since 29 Sep 2026) lets Sony use personal info for 'developing and training artificial intelligence and machine learning models'; players only got the email around Christmas ('No action is needed'); Sony collects voice/text chats, gameplay recordings, purchases - the policy doesn't say which feed AI; no AI opt-out among the privacy choices, continued use = acceptance; twist: kids' accounts get no AI exception, only UK/EEA/Swiss players can object via a form","validated","emails 24-25 Dec, coverage 26-29 Dec; videos 7 h - 2 d old",
 [82,66,84,76,86,78,84,80],
 "Demand: comp 'playstation privacy policy ai' -> Louis Rossmann 400.0k in 2 d, Clownfish TV 51.5k in 20 h, RGT 85 38.3k in 1 d, Destin 10.2k in 7 h; autocomplete 'playstation ai' -> 'playstation ai policy'; 'ps5 privacy settings' heavily autocompleted = people look for the switch. Gap: 9 videos <14 d but median 1.2k; hits are angry long-form commentary; the only 'how to turn it off' Shorts have 17-40 views and there is no real AI switch to show - nobody calmly says what the policy says, what Sony collects and what you actually can do. Momentum: hours-old videos, PC Gamer/TNW/Escapist/GameRiv all 29 Dec. Retention: 3 concrete facts + kids/UK twist. Comments: gamers react strongly ('switching to Xbox/PC?'). Share: send to the friend with a PS5. Visual: a game console + controller on the desk, the controller's chat/voice becoming paper data slips flowing into the console. Timing: today, still rising.",
 [N("https://www.pcgamer.com/software/ai/sony-updates-playstation-privacy-policy-allowing-it-to-develop-and-train-ai-on-users-data-with-no-way-to-opt-out/","PC Gamer",1,"high","effective 29 Sep; email 'GLOBAL PRIVACY POLICY UPDATE' around Christmas; voice/text message content, support calls, gameplay recordings; no opt-out found"),
  N("https://thenextweb.com/news/playstation-privacy-policy-ai-training-no-opt-out","The Next Web",1,"high","'including developing and training artificial intelligence and machine learning models'; 7 privacy choices, none for AI; continued use = acceptance; UK/EEA/Swiss can object via form; children's accounts no AI exception; 125M MAU (summer 2026); email 'No action is needed'"),
  N("https://www.escapistmagazine.com/playstations-version-10-privacy-policy-lets-sony-train-ai-on-player-data-with-no-opt-out/","The Escapist",1,"high","Version 10 (2026.08), effective 29 Sep; no opt-out; child accounts no exception; UK/EU objection rights only"),
  N("https://www.notebookcheck.net/New-PlayStation-Privacy-Policy-lets-Sony-train-AI-on-personal-data-with-no-opt-out.1488073.0.html","Notebookcheck",3,"high","Version 10 (08.2026); data incl. voice and text messages, gameplay recordings, in-game actions; settings only limit ads/recs/device data/voice chat transcription; policy doesn't say which data is used"),
  N("https://www.makeuseof.com/playstations-new-privacy-policy-lets-sony-train-ai-on-your-data-with-no-way-to-opt-out/","MakeUseOf",4,"medium","exact clause quoted; no AI switch; email on Christmas Eve"),
  N("https://gameriv.com/sony-playstation-privacy-policy-ai-training/","GameRiv",1,"medium","data types list; children's accounts covered, no AI exemption; UK right to object"),
  YT("playstation privacy policy ai","9 <14d, 2 >100k? (Rossmann 400k/2d), median 1.2k"),YT("playstation ai training data","median 655"),YT("sony ai training no opt out","opt-out how-tos 17-40 views"),
  AC("playstation ai","'playstation ai policy'"),AC("ps5 privacy","'ps5 privacy settings', 'ps5 adjust privacy settings'")],
 [45,25,30,45,30,15,30,35,0],
 ["\"PlayStation can now train AI on your data\" + no off switch","3 facts: since September / what it collects / no opt-out","would you keep playing? switch to PC? 1/2/3","what you can actually do (UK/EU form)","send to the friend who plays every night"],
 "a white/black game console standing on the walnut desk, a controller in front; the controller's voice-chat and text bubbles turn into small paper 'data slips' that float into the console's vent; a printed privacy policy unrolls from the console ('Version 10 · in effect 29 Sep'); a toggle plate on the desk with no AI switch; twist: a small kids' controller gets the same slips",False,
 gap="angry long-form only; no calm Short; opt-out how-tos 17-40 views",dem="Rossmann 400k/2d, Clownfish 51k/20h, RGT 38k/1d",comp="9 videos <14 d, median 1.2k"))
c.append(C("Hacker stole code for Google's Gemini 4 Hydrogen and Carbon models from a test environment (24-25 Dec, employee credential); Google: no sign user data was accessed","emerging","disclosed 29 Dec",
 [60,55,86,58,55,50,60,80],"Demand: CNBC 38.2k in 9 h, The Information 7.8k, 19 videos <14 d (median 104). Gap: news clips only. Relevance for 18-23: low - no user data affected, nothing to do. Momentum: hours old.",
 [N("https://aienews.org/digest/2026-12-29/","AI eNews digest (The Decoder/Bloomberg/NYT)",1,"medium",""),N("https://daily.rclabs.in/day/2026-12-29","RC Labs daily",1,"medium","no sign of tampering"),YT("gemini code stolen","19 <14d, max 38k, median 104")],
 [40,40,45,50,40,5,40,60,0],["Google got hacked","what was stolen","-","-","-"],"a sealed brass vault on the desk opening",False,gap="news clips only",dem="CNBC 38k",comp="19 videos, median 104"))
c.append(C("Codex can now build and preview iPhone/iPad apps in the browser without Xcode (Plus, Pro, Business); installing on a phone still needs a Mac with Xcode","emerging","29 Dec",
 [62,60,50,64,58,62,72,55],"Demand: 'codex ios app' median 81.9k but tutorials 1-2 mo old; 'vibe code iphone app' Mikey No Code 64.9k (11 d). Gap: 3 videos <14 d max 130 views. Facts: The Decoder + Digital Trends via digest only; developer docs page; needs Mac to install = catch. Audience: side-hustle builders, but niche.",
 [N("https://aienews.org/digest/2026-12-29/","AI eNews digest (The Decoder, Digital Trends)",1,"medium",""),N("https://developers.openai.com/codex/use-cases/native-ios-apps","OpenAI developer docs",30,"high","use-case page, date unclear"),YT("codex ios app","3 <14d max 130"),YT("vibe code iphone app","Mikey 64.9k 11 d")],
 [40,30,55,55,40,5,40,40,0],["build an iPhone app in your browser","3 steps","-","-","-"],"a phone on a stand assembling an app screen block by block",False,gap="no recent Short",dem="tutorials 80k+",comp="max 130 recent"))
c.append(C("Rabbit R1 'rebirth' OS3: the R1 becomes a voice remote for AI agents on desktop/Telegram/iMessage, but AI features now draw metered credits","experimental","24-29 Dec",
 [45,45,55,55,50,40,62,50],"Demand: rabbit's own video 84.9k (4 d); 'What happened to Rabbit R1?' 276k (2 mo). Gap: 4 recent videos. Audience: few 18-23 own an R1.",
 [N("https://www.techspot.com/news/113954-rabbit-launches-os3-agentic-ai-platform-desktop-telegram.html","TechSpot",5,"high",""),N("https://www.gadgetscout.co.uk/articles/rabbit-rebuilds-the-r1-for-os3-but-its-ai-features-now-draw.html","GadgetScout",3,"medium","metered"),YT("rabbit r1 os3","4 <14d, max 84.9k")],
 [40,50,40,50,40,10,30,50,0],["-","-","-","-","-"],"the orange gadget on the desk",False,gap="few",dem="84.9k brand video",comp="4 recent"))
c.append(C("UK graduate job ads fall to ~40,000 (Reed), entry-level work hit first by AI; juniors use AI to do more but lose ground on pay","validated","29 Dec (Reed/Guardian/TNW)",
 [70,58,55,66,72,64,55,55],"Demand: 'entry level jobs ai 2026' median 98.9k (Breaking Points 490.6k, 2 w). Gap: 'graduate jobs ai uk' 1 recent video, 448 views. But: job angle used 28 Dec (AI CVs) - overlap risk; Reed number only via TNW/Guardian digest snippets, not verified yet; UK-only.",
 [N("https://aienews.org/digest/2026-12-29/","AI eNews digest (TNW, Guardian)",1,"medium","Reed: graduate job ads 40,000"),N("https://www.cityam.com/reed-ceo-graduate-jobs-crisis-is-getting-worse/","City AM",30,"medium","older Reed CEO quote"),YT("graduate jobs ai uk","1 <14d 448"),YT("entry level jobs ai 2026","median 98.9k")],
 [40,30,55,45,30,5,35,40,0],["-","-","-","-","-"],"a stack of job ads shrinking",False,gap="UK angle uncovered",dem="entry-level AI jobs videos ~100k",comp="1 recent"))
c.append(C("Tipsy Chat, an AI companion app Apple removed in October, reportedly valued over $1B after a ~$30M round","experimental","29 Dec",
 [40,45,50,50,55,40,45,45],"Demand: 'tipsy chat ai companion' max 6.3k recent. Funding story = excluded by audience rule unless it changes something users use; app not on iOS.",
 [N("https://aienews.org/digest/2026-12-29/","AI eNews digest (TNW, Bloomberg)",1,"medium","")],[40,40,50,40,40,10,40,50,0],["-","-","-","-","-"],"-",False,gap="?",dem="weak",comp="2 recent"))
c.append(C("Anthropic's privacy policy: training opt-out doesn't apply to conversations flagged for safety review","validated","clause noted 29 Dec (policy text older)",
 [58,55,45,60,62,55,55,45],"Claude privacy angle used yesterday (Umber Finch) - overlap/fatigue; clause may be older than this week (conductatlas shows superseded captures with same carve-out) - would be misleading to call new.",
 [N("https://daily.rclabs.in/day/2026-12-29","RC Labs daily",1,"medium",""),N("https://www.anthropic.com/privacy","Anthropic Privacy Policy",60,"high","")],
 [45,30,55,40,30,5,60,40,0],["-","-","-","-","-"],"-",False,gap="?",dem="?",comp="-"))
c.append(C("KakaoTalk 'Hearts' AI agent closed beta: send messages, manage schedules and transfer money by voice/text inside the chat app","experimental","29 Dec",
 [35,60,50,55,45,40,60,45],"Korea-only closed beta; audience mostly outside Korea.",[N("https://aienews.org/digest/2026-12-29/","AI eNews digest (Unite AI)",1,"medium","")],[30,30,50,50,40,5,30,50,0],["-","-","-","-","-"],"-",False,gap="?",dem="weak",comp="-"))
c.append(C("AI-generated videos spread misinformation after the US strike on Cuba","emerging","29 Dec",
 [55,50,70,55,60,55,40,60],"Political/war topic, footage sensitive, facts move fast; weak fit with channel format.",[N("https://aienews.org/digest/2026-12-29/","AI eNews digest (Guardian)",1,"high","")],[45,40,65,60,60,40,50,60,0],["-","-","-","-","-"],"-",False,gap="?",dem="?",comp="-"))
# ---------------- carried from 2026-12-29 (evidence 1 day older) ----------------
old=json.load(open('../2026-12-29/candidates.json'))
for i in [2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19]:
  x=dict(old[i]);x['scores']=dict(x['scores']);x['scores']['trendMomentum']=max(0,x['scores']['trendMomentum']-5);x['scores']['timingAdvantage']=max(0,x['scores']['timingAdvantage']-5)
  for s in x['sources']:
    if s.get('age_days') is not None:s['age_days']=s['age_days']+1
  x['score_reasons']='[carried from 2026-12-29 cycle; momentum/timing -5] '+x['score_reasons'];c.append(x)
# used yesterday
for i in [0,1]:
  x=dict(old[i]);x['used_before']=True;x['score_reasons']='[USED 29 Dec] '+x['score_reasons'];c.append(x)
for t,w in [("OpenAI IPO prioritising revenue ($1.25T target)","finance - excluded by audience rule"),("Five frontier AI CEOs to testify 9 Feb 2027","policy, weeks away"),
 ("Trump lets Export Controls Modernization Act become law","geopolitics"),("SpaceX reportedly buys Cursor for $60B","corporate deal, single report"),("Robbyant ~$840-898M raise","funding; sources disagree"),
 ("Physical Intelligence $1.5B","funding"),("Wand AI buys Quantillium","corporate"),("Sarvam AI $26.9M India grant","funding"),("Moore Threads MTT S180 96GB GPU","hardware, China market"),
 ("Emotiv brain-controlled humanoid CES 2027","event demo not yet happened"),("CES 2027 car tech","cars, not this audience"),("Tripura AI in government schools","local India"),
 ("IIT Madras AI film festival","local"),("Crypto-mining campaign targets Claude Code/Cursor logins","developer security"),("LiteLLM gateways hacked","developer"),("Mistral Vibe sandbox breach","developer, 1-2 sources"),
 ("Amazon health assistant security flaws","health/enterprise; Amazon disputes"),("OpenAI Birch–Swinnerton-Dyer proof claim","maths research, unverified"),("China 81-article draft AI law","foreign policy"),
 ("FoFBench reward-seeking study","lab research"),("Pakistan Supreme Court AI video evidence","legal, local"),("Higgsfield adds Muse Video 2","Muse Video 2 used 18 Dec"),
 ("Snap patent: your face in unskippable ads","used as twist 25 Dec"),("Claude Desktop 'Umber Finch' follow-up (<10% of accounts, data deleted)","used 29 Dec slot 1 - same story"),
 ("Claude Docs/Slides 'slop' critique (Verge)","opinion piece; product 3 months old (Sep)"),("Claude Opus engineer 'allowed to kill' quote","sensational, defence"),
 ("Google cryptanalysis safeguards for Gemini","same angle as 24 Dec 'Claude refusing math'"),("CNET Gemini Agent review","Gemini Agent used 15 Dec"),("DeepSeek new model rumour","rumour, single tweet"),
 ("Nadella questions AI benefits","opinion"),("Waymo cleared for Philadelphia/Pittsburgh","cars/US local"),("AWS ends AI chip discounts","enterprise"),("Qwen3-Coder price cut","API pricing")]:
  c.append(S(t,w))
json.dump(c,open('/home/claude/videos-repo/engine/data/cycles/2026-12-30/candidates.json','w'),indent=1,ensure_ascii=False)
print(len(c),sum(1 for x in c if x.get('screened')))
