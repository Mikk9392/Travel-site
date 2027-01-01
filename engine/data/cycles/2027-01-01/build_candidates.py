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
D='2027-01-01'
c=[]
# 1 AI job interviews
c.append(C("Your next job interview might be with an AI: 63% of US job seekers have already had an AI interview (Greenhouse 2026, n=1,200 US); the viral 'Burger King AI interviewer Karen' clip (~8M views) is a comedy skit - Burger King says it uses no such tool (Snopes: Miscaptioned); Chicago Booth field study: AI-interviewed applicants 12% more likely to get an offer; twist: 70% were never clearly told upfront an AI would evaluate them / 38% walked out of a hiring process because of an AI interview","validated","evergreen viral format (pranks 2 mo old) + 'ai interviewer' 2 videos >100k in 14 d; new-year job-hunt season",
 [90,80,62,82,85,82,78,70],
 "Demand: comp 'ai interviewer' -> median 495,858 views, 6 videos <14 d, 'Psychologist Grills an AI Chatbot' 1.97M in 2 w; 'ai job interview prank' median 679,944 (Graham Raabe 7.9M, 'Obviously Lying To My AI Job Interviewer' 3.07M, 'How To Fail An AI Job Interview' 1.65M in 1 mo); autocomplete 'ai job' -> 'ai job interview', 'ai job interview trolling', 'pranks', 'fail', 'shoe on head', 'burger king' (top 6 of 10). Gap: only 1 prank video <14 d (75k); all big videos are comedy - none tells an 18-23 job seeker what is real (63%, the fake clip, what happens to your answers). Momentum: moderate - trend peaked Nov, still in autocomplete today; January = job-hunt season. Retention: fake-or-real reveal mid-video. Comments: 'have you had one?' Share: send to friend applying for part-time jobs. Visual: laptop with a video-interview app + recording light + an AI 'interviewer' waveform. Timing ok, not date-bound.",
 [N("https://www.greenhouse.com/newsroom/63-of-job-seekers-have-faced-an-ai-interview-most-havent-had-a-good-one-yet","Greenhouse (report)",244,"high","63% interviewed by AI (US n=1,200), 38% walked away, 70% not told upfront, 51% never heard back, 46% want option of a human"),
  N("https://fortune.com/2026/05/04/4-in-10-job-candidates-bailed-hiring-rounds-required-ai-interview/","Fortune",242,"high","nearly 4 in 10 bailed because of AI interview; Greenhouse data"),
  N("https://www.siliconera.com/nandemo/florida-burger-king-ai-interview/","Siliconera",46,"medium","Nick Reid skit ~8M views; Burger King says fake; Snopes Miscaptioned; Greenhouse nearly two-thirds, 38%"),
  N("https://www.yahoo.com/news/us/articles/fact-check-watch-video-alleged-204300698.html","Snopes via Yahoo",50,"high","Miscaptioned; Burger King: does not use, not aware of US/Canada franchisee using such tool"),
  N("https://www.fastcompany.com/91639472/people-cant-stop-trolling-ai-job-interviewers","Fast Company",51,"high","trolling trend; Nick Reid ~8M on X, Graham Raabe 6.3M; UChicago study +12% offers, +17% 30-day retention"),
  N("https://www.eweek.com/news/ai-job-interviews-study/","eWeek",300,"medium","AI-interviewed applicants 12% more likely to get an offer"),
  N("https://www.chicagobooth.edu/review/does-ai-beat-humans-recruiting","Chicago Booth Review",280,"high","field experiment AI voice interviews vs human recruiters"),
  YT("ai interviewer","6 <14d, 2 >100k, median 495,858"),YT("ai job interview prank","1 <14d (75k), median 679,944"),AC("ai job","ai job interview / trolling / pranks / fail / shoe on head / burger king")],
 [35,35,12,45,45,5,20,25,10],[88,82,86,72,84],"Laptop on the desk running a video-interview app with a glowing REC light; an amber 'AI interviewer' waveform orb; a printed application; 3 facts as physical moments (63 of 100 chairs?)",True,False,
 "Comedy pranks have millions of views but no short explains what is real for job seekers","ai interviewer median 496k; prank videos 1.6-7.9M","comedy skits only; news clips none in 14 d"))
# 2 ChatGPT ads
c.append(C("4 in 10 free ChatGPT users now see ads: Similarweb - 40% of eligible Free/Go users worldwide saw at least one ad in November (3% in March), 181,040 advertisers by 30 Nov; OpenAI: chats private from advertisers, ad personalisation can be turned off and ad data cleared, no ads for under-18s or next to health/mental health/politics; Plus and up ad-free","validated","Similarweb data 14-15 Dec",
 [60,78,55,72,74,72,70,55],
 "Demand: 'chatgpt ads' median 25.9k but top results are advertiser how-tos; 'chatgpt ads opt out' median 536; autocomplete 'chatgpt a' -> 'chatgpt ads'. Gap: no consumer explainer <14 d (3 videos, max 8.8k, all marketers). Momentum: data 17 d old. Facts: 40% and 181k only from Similarweb (reported by PPC Land, FourWeekMBA, MediaPost) = one primary source.",
 [N("https://ppc.land/chatgpts-advertisers-keep-arriving-half-of-them-dont-stay/","PPC Land",17,"medium","Similarweb 40% worldwide Nov, US 42%, 181,040 advertisers, 51% retention"),N("https://fourweekmba.com/ai-chatgpt-ads-reach-4-in-10-free-and-go-users-how-to-opt-out/","FourWeekMBA",9,"medium","40% Free/Go saw an ad"),
  N("https://openai.com/index/our-approach-to-advertising-and-expanding-access/","OpenAI",350,"high","ads Free/Go; personalization off; no under-18; no sensitive topics"),YT("chatgpt ads opt out","3 <14d, max 8.8k"),YT("chatgpt ads","2 <14d")],
 [30,25,30,40,45,5,25,35,0],[74,66,70,60,62],"Phone with a chat where a sponsored card slides in; a paper coupon",True))
# 3 AB 1609
c.append(C("California AB 1609 from 1 Jan 2027: big companies (>$500M revenue) must say when you're chatting with a bot, give an easy way to reach a human, try to connect within 15 minutes","validated","in force today",
 [55,85,70,70,72,74,65,92],
 "Demand: 'right to talk to a human ai california' median 6, ABC7 5.5k; evergreen frustration with support bots. Gap: 3 videos <14 d, max 5.5k. Overlap: third 'new AI law on 1 Jan' in 2 days (yesterday slot 1 and 2 were law angles) -> angle repeat.",
 [N("https://ktla.com/news/california/new-california-law-targets-ai-chatbots-in-customer-service-requires-access-to-humans/amp/","KTLA",27,"high","disclose, reach a human, >$500M revenue"),N("https://www.moring.ai/learn/ai-laws-january-2027/","Moring",3,"medium","15 minutes"),N("https://www.ibtimes.co.uk/california-law-human-customer-service-ai-bots-1837870","IBTimes",20,"medium","15-minute rule, fines"),
  YT("right to talk to a human ai california","3 <14d, max 5.5k")],
 [20,20,20,40,50,5,20,40,0],[70,65,72,60,70],"Phone support chat -> 'talk to a human' button",True,False,"","","",))
# 4 Gemini code stolen
c.append(C("Hacker stole code for Google's Gemini 4 Hydrogen and Carbon (24-25 Dec) via an employee credential; Google 8-K, no sign of user data access; FBI investigating","emerging","disclosed 29 Dec",
 [85,25,90,58,60,55,55,70],"Demand: 'gemini code stolen' 20 <14 d, 1.94M in 1 d, 4 >100k. Gap: saturated (20/20 recent, big channels). Changes nothing for users.",
 [N("https://www.theverge.com/tech/1063534/google-gemini-hydrogen-carbon-ai-code-theft-fbi","The Verge",2,"high","FBI"),N("https://aienews.org/digest/2026-12-30/","AIE News",2,"medium","8-K"),YT("gemini code stolen","20 <14d, 1.94M")],
 [85,30,20,45,50,5,30,70,10],[70,60,50,25,50],"Vault + laptop",True))
# 5 Grok trained on Claude
c.append(C("NYT: SpaceX/xAI engineers used Anthropic's Claude to train Grok for over a year; Anthropic cut access","experimental","30-31 Dec",
 [55,45,75,55,72,55,45,70],"Demand: 'grok trained on claude' 20 <14 d, max 32k. Single primary source (NYT), companies no comment. Drama, no change for users; celebrity dependent.",
 [N("https://the-decoder.com/elon-musks-spacexsi-reportedly-trained-grok-on-claudes-answers/","The Decoder",2,"medium","NYT report"),N("https://dailyai.report/archive/2026-12-30","Daily AI Report",2,"medium","same"),YT("grok trained on claude","20 <14d, max 32k")],
 [60,40,55,40,50,5,45,70,70],[65,55,70,25,45],"Two chat bubbles",False))
# 6 Alexandr Wang
c.append(C("Meta AI chief Alexandr Wang leaked audio: 'humans are so stupid', apology","emerging","29-30 Dec",
 [78,30,85,55,88,65,45,70],"Demand: 20 <14 d, max 225k (1 d). Gap: saturated by news. Slur in recording; celebrity.",
 [N("https://decrypt.co/385846/meta-ai-chief-apologizes-leaked-audio-reveals","Decrypt",2,"high",""),N("https://www.engadget.com/2359570/meta-ai-chief-says-humans-are-so-stupid-in-leaked-comments/","Engadget",2,"high",""),YT("alexandr wang humans stupid","20 <14d")],
 [75,35,10,40,60,10,40,75,90],[80,60,88,25,65],"Paper quote",True,True))
# 7 Camera Coach
c.append(C("Google removes Pixel Camera Coach (Pixel 10/11) on 31 Jan 2027 - second AI feature pulled after Daily Hub","emerging","29 Dec",
 [30,70,45,55,55,45,65,60],"Demand: 'pixel camera coach removed' median 90, max 79. Niche (Pixel owners).",
 [N("https://9to5google.com/2026/12/29/pixel-10-11-camera-coach/","9to5Google",3,"high",""),N("https://www.droid-life.com/2026/12/29/google-kills-off-camera-coach-on-pixel-10-and-11/","Droid Life",3,"high",""),YT("pixel camera coach removed","3 <14d, max 79")],
 [20,40,10,40,50,5,15,50,0],[50,50,45,40,40],"Phone camera",True))
# 8 Claude holiday
c.append(C("Claude holiday promotion: paid plans' usage counts half until 3 Jan 2027 4pm PT (+ usage reset 24 Dec); free excluded","emerging","ends in 2 days",
 [40,55,55,50,45,50,40,70],"Demand: 'claude double usage' median 115. Paid plans only; short lifespan (2 days).",
 [N("https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion.md","Claude Help Center",8,"high",""),N("https://aiweekly.co/alerts/anthropic-halves-paid-claude-usage-weighting-through-january-3","AI Weekly",8,"medium",""),YT("claude double usage","8 <14d, median 115")],
 [30,60,10,35,45,5,20,95,0],[45,45,40,40,35],"Laptop + hourglass",True))
# 9 Gemini Live background
c.append(C("Gemini Live keeps working after you hang up (free, Android/iOS, 70+ languages): builds Sheets/Docs from camera or screen, asks before sending email","validated","launched 14-15 Dec",
 [72,40,55,65,55,62,72,45],"Demand: 'gemini live background tasks' 14 <14 d, 1 >100k, top 7.4M (1 mo). Gap: many tutorials already. Overlap: Gemini Agent tab 15 Dec. 17 d old.",
 [N("https://www.androidheadlines.com/2026/12/gemini-live-background-tasks-free-android-ios-update.html","Android Headlines",17,"high",""),N("https://ppc.land/gemini-live-keeps-working-after-users-hang-up-free-in-70-languages/","PPC Land",17,"medium",""),YT("gemini live background tasks","14 <14d")],
 [60,40,15,45,50,5,20,50,0],[65,60,50,60,55],"Phone + closet camera -> spreadsheet",True))
# 10 Galaxy AI
c.append(C("Samsung's $4.99 Galaxy AI Premium plan reportedly paused: module removed from One UI 9.5 beta, free photo-to-video cap lifted (SamMobile); may return with S27 (17 Feb)","emerging","15 Dec",
 [45,60,40,55,55,55,60,45],"Demand: 'galaxy ai subscription' 1 <14 d, median 1.6k. Single-outlet confirmation (SamMobile + Telegram leaker).",
 [N("https://sammobile.com/news/is-samsung-shelving-galaxy-ai-premium-plan","SamMobile",17,"medium",""),YT("galaxy ai subscription","1 <14d")],
 [25,45,55,40,50,5,40,50,0],[55,50,55,40,45],"Phone",False))
# 11 AI chess
c.append(C("ChatGPT/Gemini/Meta AI vs Stockfish chess - evergreen entertainment (autocomplete 'chatgpt chess', 'chatgpt vs stockfish', 'meta ai vs chatgpt chess', 'snapchat ai chess')","experimental","autocomplete today; no news",
 [80,30,40,70,70,55,70,30],"Demand: 'chatgpt vs stockfish' median 2.41M, but 1 video <14 d. No news hook; format = gameplay (GothamChess owns it); nothing to verify for 'AI news'.",
 [YT("chatgpt vs stockfish","1 <14d, median 2.41M"),AC("chatgpt","chatgpt chess / chatgpt vs stockfish / chatgpt vs martin")],
 [80,40,40,60,40,10,20,40,40],[75,70,70,30,55],"Chess board",False))
# 12 New year AI photo trend
c.append(C("New Year 2027 AI photo-editing prompts (ChatGPT/Gemini, '2026 vs 2027 handshake with future self')","experimental","16 videos <14 d",
 [60,30,70,55,50,60,70,60],"Demand: 'chatgpt new year photo editing' 16 <14 d, max 93.6k, median 3.4k. Saturated by prompt channels; tutorial, not news.",
 [N("https://www.gizbot.com/how-to/tips-tricks/2026-vs-2027-ai-photo-trend-handshake-prompt-gemini-chatgpt-130719.html","Gizbot",3,"medium",""),YT("chatgpt new year photo editing","16 <14d")],
 [75,60,5,40,40,20,10,90,0],[60,50,40,55,50],"Photo",False))
# 13 Codex iPhone
c.append(C("Codex Cloud previews iPhone/iPad apps in the browser/on iPhone (Plus, Pro, Business); installing still needs a Mac with Xcode","emerging","29-31 Dec",
 [55,45,70,58,55,50,65,65],"Demand: 'codex iphone app' 9 <14 d, OpenAI 108k. Dev-leaning; Plus $20 required.",
 [N("https://www.positioniseverything.net/ai/news/","Position Is Everything",3,"medium",""),N("https://headlinesbriefing.substack.com/p/technology-thursday-december-31-2026","Headlines Briefing",1,"medium",""),YT("codex iphone app","9 <14d")],
 [50,35,20,45,50,5,25,50,0],[55,55,45,55,45],"Phone + laptop",True))
# 14 ChatGPT wrapped
c.append(C("No official 'Your Year with ChatGPT' 2026 recap announced (2025 edition came 22 Dec); DIY recap prompts + data export","experimental","15 Dec",
 [45,55,40,55,55,55,60,60],"Demand: 'chatgpt wrapped 2026' median 46, max 7k. Unverified whether OpenAI shipped it later (only Gulf News/Fello AI as of 14-15 Dec).",
 [N("https://gulfnews.com/technology/chatgpt-wrapped-2026-what-happened-to-your-year-end-recap-1.500784088","Gulf News",17,"medium",""),N("https://techradar.com/ai-platforms-assistants/dont-want-to-wait-for-openai-here-are-two-simple-prompts-to-make-your-very-own-2026-chatgpt-recap","TechRadar",22,"high",""),YT("chatgpt wrapped 2026","3 <14d")],
 [30,50,50,40,45,5,40,80,0],[55,50,50,50,55],"Phone recap cards",False))
# 15 Claude retention
c.append(C("Claude Opus 5.6 prompts/responses kept 30 days by default, even for zero-data-retention API customers","emerging","21-30 Dec",
 [35,60,50,50,50,40,45,50],"Demand: max 35k (1 d), median 11. API/enterprise issue, not consumers.",
 [N("https://www.notebookcheck.net/Anthropic-mandates-30-day-data-retention-on-Claude-Opus-5-6-even-for-ZDR-customers.1486906.0.html","Notebookcheck",8,"high",""),N("https://claude.com/es/changelog/claude-opus-5-6-data-retention","Claude changelog",11,"high",""),YT("claude data retention 30 days","8 <14d")],
 [30,40,10,40,50,5,30,50,0],[40,40,45,35,35],"Server",True))
# 16 AI 2027 predictions
c.append(C("What AI will change for you in 2027 (predictions list)","experimental","New Year: 'ai 2027 prediction' 14 videos >100k in 14 d",
 [88,35,85,65,70,65,60,80],"Demand: 'ai 2027 prediction' 18 <14 d, 14 >100k (Economist 2.32M in 4 d). Gap: saturated. Facts: predictions are not verifiable - violates true-facts rule unless limited to confirmed dated events (few for this audience).",
 [YT("ai 2027 prediction","18 <14d, 14 >100k"),AC("ai 2027","ai 2027 prediction / report / scenario")],
 [75,40,75,45,50,5,55,70,20],[75,65,75,55,60],"Calendar",False))
# 17 Spotify AI artists
c.append(C("Spotify's 18 biggest AI artists lost ~66% of monthly listeners June-Dec (14.3M -> 4.9M)","emerging","30 Dec",
 [60,55,55,62,65,60,60,55],"Demand: 'spotify ai artists' median 100k but 0 <14 d. Overlaps AI-music-filter video 30 Dec (slot 2). 1 source found (Daily AI Report).",
 [N("https://dailyai.report/archive/2026-12-30","Daily AI Report",2,"medium",""),YT("spotify ai artists","0 <14d")],
 [30,35,50,40,50,10,35,50,0],[60,55,60,40,55],"Vinyl + phone",False,True))
# 18 Apple age checks
c.append(C("California Digital Age Assurance Act from 1 Jan 2027: Apple asks new California accounts for age; parents confirm teens' ages; apps get age signals","validated","in force today",
 [50,70,60,55,60,60,55,85],"Demand: 'apple age verification california' 5 <14 d, max 69; older videos 145k. Not an AI story (age signals), teen-focused (our audience 18+ only as account holders); law angle again.",
 [N("https://www.macrumors.com/2026/12/23/apple-account-rules-california/","MacRumors",9,"high",""),N("https://9to5mac.com/2026/12/23/apple-details-age-assurance-requirements-for-california-alabama-rollout-paused/","9to5Mac",9,"high",""),YT("apple age verification california","5 <14d, max 69")],
 [20,30,15,40,50,5,25,40,0],[55,50,55,40,55],"Phone age prompt",True))
# 19 Free trials
c.append(C("Free AI trials that flipped to paid on 1 Jan: Google AI Pro student year renews at $19.99/mo unless cancelled; Galaxy XR / foldable Gemini offers; Pika Fish Audio back to normal price","validated","deadline 31 Dec",
 [55,60,60,62,55,70,55,80],"Demand: 'free ai trial cancel' median 1.4k. Overlap: 12 Dec video used exactly the Gemini-student-renewal twist. Sources: FourWeekMBA + Lumichats (both secondary).",
 [N("https://fourweekmba.com/ai-free-ai-offers-ending-december-31-which-turn-paid/","FourWeekMBA",10,"medium",""),N("https://lumichats.com/blog/ai-price-changes-january-2027","Lumichats",3,"medium",""),YT("free ai trial cancel","2 <14d")],
 [30,30,25,35,45,5,25,50,0],[60,55,50,75,65],"Calendar + card",True,True))
# 20 Muse in Instagram DMs
c.append(C("Meta Muse in Instagram DMs: turns saved posts into plans/grocery lists, Messages connector can write for you (US, CA, MX, JP, SG)","validated","25 Nov",
 [55,50,30,60,60,55,65,35],"Demand: autocomplete 'meta ai muse'; 36 d old; Muse covered 18 and 21 Dec.",
 [N("https://digitaltrends.com/social-media/meta-brought-muse-directly-to-instagram-dms-now-you-dont-even-have-to-leave-the-app-to-let-an-ai-plan-your-life","Digital Trends",37,"high","")],
 [40,45,25,40,50,5,25,40,0],[55,50,50,50,45],"Phone DMs",False,True))
def S2(t,w):return S(t,w)
for t,w in [("Oracle/Broadcom $15.7B loan for OpenAI chips","finance - excluded by audience rule"),("Nvidia $12.9B buyout","finance"),("Positron $230M/$875M raise","funding"),
 ("Indian AI startups raised $1.7B","funding/regional"),("South Korea KRW 4.6T frontier AI plan","foreign policy"),("South Korea: civil servants may hang up on AI agents","foreign/local"),
 ("China draft AI law (81 articles)","foreign policy"),("Megaspeed Nvidia chip smuggling charges Singapore","enterprise/legal"),("SK hynix HBM4E mass production","chips, not user-facing"),
 ("Moore Threads MTT S6000 chip","chips"),("Intel Nova Lake / AMD Medusa leaks","hardware rumours"),("1X NEO humanoid deliveries","not this audience (price, Bay Area friends & family)"),
 ("Figure 400 humanoids dishwashers","enterprise"),("Zeroth 5,000 M1 humanoids","enterprise/China"),("XPENG robot profits","finance"),("ByteDance SeedWorld world model","partners-only preview"),
 ("Qwen-Image-3.5 hundreds of edits","model claim, 1 source, not in apps they use"),("Qwen-Audio-4 TTS pricing","developer"),("Ling-3.3-flash open model","developer"),
 ("Mistral Vibe sandbox breach","developer tool"),("AWS Bedrock Managed Agents for OpenAI","enterprise"),("GitHub secret scanning for Anthropic tokens","developer"),
 ("Group-IB AI agents attacked Exchange servers","security, 1 source"),("Spain DGT AI cyberattack arrest","local security"),("French PM AI cyberattack wave","foreign"),
 ("Anthropic 'Glistening Summit' replacement claim","unverified single report"),("Claude 5.6 bans genealogy research","forum claim, 1 source; Claude 5.6 refusals used 24 Dec"),
 ("Kalshi odds on Claude 6","prediction markets/betting"),("OpenAI math proof claims (BSD conjecture)","unreviewed research, not user-facing"),("Riemann hypothesis Lean proofs","unverified research"),
 ("Microsoft Suleyman: AI surpasses humans by end 2027","opinion/prediction"),("Google AI Mode Wallet/hotel booking","US, finance-adjacent, 1 source"),("Google AI Overviews follow-up autocomplete","no official announcement"),
 ("Gemini API prices double 1 Jan","developer pricing"),("Copilot Business discount ends","enterprise"),("GitHub Copilot review discount ends","developer"),
 ("Samsung Galaxy S27 launch 17 Feb","phone launch not yet, AI details rumoured"),("iOS 27 standalone Siri app","old (June-Sep 2026)"),("NEJM AI adds AI checks to peer review","academic"),
 ("NFPrompt shutdown","crypto/NFT, 1 source"),("YouTube AI age estimation","old (Aug 2025), no news this week"),("Instagram AI label rule","used 22 Dec"),
 ("Colorado/California AI decision rights 1 Jan","used 31 Dec slot 1"),("Washington AI companion law 1 Jan","used 31 Dec slot 2"),("Character.AI new law","covered by 31 Dec companion video"),
 ("Steam AI games","used 28 Dec"),("Claude Desktop Umber Finch","used 29 Dec"),("Google Gemini 4 stolen code deep-dive on weights (Helen Toner)","speculation")]:
  c.append(S2(t,w))
json.dump(c,open(f'/home/claude/videos-repo/engine/data/cycles/{D}/candidates.json','w'),indent=1,ensure_ascii=False)
print(len(c),sum(1 for x in c if x.get('screened')))
