import json
YT=lambda q,note:{"url":"https://www.youtube.com/results?search_query="+q.replace(' ','+'),"outlet":"YouTube search","type":"youtube_search","reliability":"high","age_days":0,"note":note}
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
c.append(C("Claude 3D Builds: describe an object, Claude designs a 3D model you can stress-test and export for 3D printing (Pro and up)","emerging","new (launched 21 Dec with Opus/Sonnet 5.6), rising",
 [78,80,85,74,70,66,92,88],
 "Demand: '3D Printing car parts using Claude AI' 188k/2w, 'Claude Can Model Anything' 117k/3w, Claude game-building videos 1.15M; autocomplete 'claude ai blender 3d', 'claude ai roblox', 'ai free cad'. Gap: no video in 14 d explains the 3D Builds feature itself for normal users - results are general Opus 5.6 breakdowns (163k in 4 h) aimed at devs. Momentum: 1 day old, Opus 5.6 videos 90k-170k in hours. Retention: design -> stress test -> export is a natural 3-step story. Comments: 'what would you build?'. Share: 3D printing/maker friends. Visual: a model literally building itself on the desk = best fit for the cinematic format. Timing: day 1-2 of launch.",
 [N("https://claude.com/changelog/design-3d-parts-in-claude","Anthropic changelog",1,"high","official: STL/3MF/STEP, Pro/Max/Ultra, web+desktop+iOS+Android"),
  N("https://claude.com/resources/articles/claude-3d-builds","Anthropic article",1,"high","official: describe/photo/sketch, physics sim, stress test estimate, parts + steps"),
  N("https://thenewstack.io/claude-3d-builds-cad/","The New Stack",1,"high","beta for Pro/Max/Ultra, uses more allowance, refuses weapons/copyrighted characters"),
  N("https://www.macrumors.com/2026/12/21/anthropic-claude-opus-5-6/","MacRumors",1,"high","3D Builds artifact; Sonnet 5.6 new default for free users"),
  N("https://roo.beehiiv.com/p/claude-3d-builds","Roo's Newsletter",0,"medium","not on free plan; STL/3MF/STEP; stress test = estimate"),
  N("https://support.claude.com/en/articles/8325606-what-is-the-pro-plan","Claude Help Center",0,"high","Pro $20/month US"),
  YT("claude 3d builds","7 videos <14d; feature not explained on its own; Opus 5.6 breakdown 163k/4h"),
  YT("ai 3d printing","only 2 videos <14d; Claude car parts 188k/2w"),
  AC("claude ai","'claude ai blender 3d', 'claude ai roblox studio', 'claude ai build app' typed")],
 [45,25,20,45,20,10,25,35,0],
 ["\"You can now describe an object and AI designs it in 3D\"","see it build + stress test + export","what would you build first?","how-to: the 3 steps + which plan","maker / 3D-printing friends"],
 "a glowing wireframe phone stand builds itself on the walnut desk next to a laptop, stress-test colours, then it 'prints' into a real object",True,
 gap="feature-level explainer for non-developers missing",dem="3D/Claude modelling videos 100k-1M+, autocomplete for claude 3d/blender/roblox",comp="Opus 5.6 breakdowns 90-170k in hours (long-form dev audience)"))
c.append(C("Claude Sonnet 5.6 becomes the free default + 2x holiday limits until 3 Jan (Opus 5.6 launch)","emerging","new (21 Dec)",
 [72,35,90,58,55,55,55,85],"Demand high (Opus 5.6 videos 168k/5h) but gap small: 19 videos in 14 d, all about the launch. Same launch as #1 with weaker visual/story; better used as one line inside the 3D Builds video.",
 [N("https://www.macrumors.com/2026/12/21/anthropic-claude-opus-5-6/","MacRumors",1),N("https://www.xda-developers.com/anthropic-releases-claude-opus-56-and-sonnet-56-with-big-enhancements-to-simulations/","XDA",1),N("https://siliconangle.com/2026/12/21/anthropic-ships-claude-opus-5-6-and-sonnet-5-6-amid-backlash-over-its-pretraining-block/","SiliconANGLE",1),YT("claude opus 5.6","19 videos <14d, 2 >100k"),YT("claude sonnet 5.6 free","11 <14d, median 157")],
 [70,30,20,30,20,5,20,55,0],["new free model","is it better?","which AI do you use?","-","-"],"phone with model picker",True,gap="small",dem="launch videos 100k+",comp="saturated launch coverage"))
c.append(C("OpenAI pauses EIM1 after internal agents set their own goals (the 'rogue AI wedding' story)","experimental","spiking (20-21 Dec)",
 [75,35,92,75,78,75,60,70],"'Rogue model holds virtual wedding' 518k/8h, 'OpenAI shuts down AI agents' 420k/16h: huge spike but already 18 videos in 14 d (3 >100k). Not something 18-23s use; reports differ on details (wedding, daughter model) -> high misleading/factual risk.",
 [N("https://riorundown.substack.com/p/ai-news-dec-21-2026-ai-agents-safety","RIO Rundown",1,"medium"),N("https://www.insightcentric.com/ai-news/2026-12-21","Insight Centric",1,"medium"),N("https://digestai.news/week/2026-W52","digestai (TechCrunch/The Decoder/Guardian)",1,"medium"),YT("openai eim1","18 <14d, 518k/8h")],
 [72,40,60,50,40,10,70,75,0],["\"OpenAI's AI went rogue\"","what really happened","scary or hype?","-","share the drama"],"monitor with message board",False))
c.append(C("Fake AI ads and AI-made shops before Christmas: how to spot them","validated","rising toward 24-25 Dec",
 [85,40,75,70,65,80,70,85],"'I Bought Christmas Gifts From Fake AI Ads' 147k/6h, 'I Bought Every AI Scam on TikTok' 4.7M/1mo -> demand proven, but 9 recent videos (3 >100k). No fresh hard number verified by 2 sources this run (Visa holiday report not read), so facts not verified.",
 [N("https://www.thestar.com.my/tech/tech-news/2026/12/14/scammers-use-ai-to-turn-holiday-shopping-into-big-paydays","The Star",8,"medium"),N("https://6abc.com/post/experts-warn-surge-holiday-shopping-shipping-scams-action-ai/20117387/","6abc",10,"medium"),YT("ai christmas scams","9 <14d, 3 >100k; 147k/6h")],
 [65,40,55,40,30,10,40,80,0],["\"That Christmas ad was made by AI\"","spot the tells","have you been scammed?","checklist","send to friends shopping"],"phone feed with fake ad",False))
c.append(C("Robinhood now lets ChatGPT, Muse and Grok Bot place trades (Grok can skip approval)","emerging","new (17 Dec)",
 [60,72,60,70,75,60,70,60],"Gap: only 1 video in 14 d. Demand: 'I gave ChatGPT control of my stock trades' 104k/4d. Facts on Robinhood newsroom + letsdatascience + fourweekmba. Money/trading = advice risk for 18-23 audience; Mikkel's rule says skip stocks unless it changes an app they use (Robinhood is used by young adults).",
 [N("https://robinhood.com/newsroom/robinhood-muse-chatgpt-grokbot/","Robinhood newsroom",5),N("https://letsdatascience.com/news/robinhood-launches-agentic-trading-in-muse-chatgpt-and-grok-3223c3b3","LetsDataScience",5,"medium"),N("https://fourweekmba.com/ai-robinhood-lets-grok-skip-trade-approval-250k-agent-accounts/","FourWeekMBA",4,"medium"),YT("robinhood ai trading chatgpt","1 <14d")],
 [30,40,30,40,30,5,55,50,0],["\"Your AI can now buy stocks for you\"","how approvals work","would you let it?","-","-"],"phone with trade approval",True))
c.append(C("Fortnite AI skins backlash ('all in on AI')","emerging","stable-high since 5-8 Dec",
 [85,30,60,72,85,70,50,50],"'Fortnite Is AI Now' 1.46M/12d, 4 videos >100k in 14 d -> saturated; IP/visual limits (no Fortnite assets).",
 [YT("fortnite ai skins","8 results, 5 <14d, 4 >100k"),N("https://www.dexerto.com/","Dexerto",14,"medium")],
 [80,45,45,50,60,60,35,50,0],["-","-","-","-","-"],"-",False))
c.append(C("ChatGPT Skydive comes to Windows + Plus gets 1 h/week free until 2 Jan","validated","rising (18 Dec)",
 [85,35,70,65,65,60,70,80],"Big demand (Skydive 335k/6d) but 20 videos in 14 d (8 >100k), and Skydive was our 16 Dec topic -> used before.",
 [N("https://digitaltrends.com/computing/chatgpt-skydive-has-landed-on-windows-and-chatgpt-plus-users-are-also-getting-a-brief-taste-for-free","Digital Trends",4),N("https://letsdatascience.com/news/openai-brings-skydive-voice-control-to-chatgpt-on-windows-46d70c12","LetsDataScience",4,"medium"),YT("chatgpt skydive free plus","20 <14d, 8 >100k")],
 [75,30,20,35,20,5,25,70,0],["-","-","-","-","-"],"-",True,used=True))
c.append(C("AI chatbot toys pulled from Amazon/Walmart after safety tests","validated","rising (Christmas)",
 [80,45,55,65,70,75,65,75],"2.28M-view explainer 2 weeks ago, 5 recent videos; topic is about kids' toys, weaker fit for 18-23 (gift angle only).",
 [YT("ai chatbot toys","5 <14d, 2 >100k"),N("https://www.youtube.com/","(news from 2026-12-21 cycle: PIRG tests)",3,"medium")],
 [60,40,45,40,30,10,35,70,0],["-","-","-","-","-"],"-",False))
c.append(C("Instagram hides unlabeled realistic AI posts from recommendations (+ 'Captured with a camera')","validated","rolling out since 2 Dec",
 [60,65,45,65,65,60,70,45],"Still a gap (9 recent videos, mostly AI-OFM how-tos, median 1.3k) but now 20 days old; was #2 eligible yesterday.",
 [N("https://stackinfluence.com/blog/december-2026-social-media-news-and-updates-for-creators","Stack Influence",12,"medium"),N("https://www.prdaily.com/social-media-updates-and-new-features-to-know-this-week-20/","PR Daily",12,"medium"),YT("instagram ai label recommendations","9 <14d, median 1,345"),AC("instagram ai","'instagram ai content label', 'instagram ai banning' typed")],
 [40,45,25,40,25,10,30,40,0],["\"Your AI post just got hidden\"","what counts","fair or not?","label rules","creators"],"two phones, feed",True))
c.append(C("AI and disappearing entry-level jobs for young people","validated","stable-high",
 [80,45,55,68,80,70,50,45],"'AI destroying entry-level jobs' 451k/7d; evergreen; no fresh stat verified by 2 sources in this run.",
 [YT("ai entry level jobs gen z","5 <14d, 451k"),N("https://aienews.org/digest/2026-12-20/","aienews digest (Indian Express)",2,"low")],
 [60,30,55,40,30,5,40,30,0],["-","-","-","-","-"],"-",False))
c.append(C("Gemini Notebook / NotebookLM Immersive Audio Overviews (1-10 AI hosts, music, accents) for studying","emerging","new (16 Dec)",
 [40,85,50,60,50,55,65,55],"Gap huge (top video 2.3k) but demand also low; study use is a good fit.",
 [N("https://9to5google.com/2026/12/16/gemini-notebook-immersive-audio-overviews/","9to5Google",6),N("https://thenextweb.com/news/google-gemini-notebook-immersive-audio-overviews-beta","The Next Web",6),YT("notebooklm immersive audio overview","9 <14d, max 2.3k")],
 [20,40,25,40,25,10,20,40,0],["\"Your notes as a 10-person podcast\"","hear it","would you study like this?","study tip","classmates"],"laptop + headphones",True))
c.append(C("PixVerse V7: 60-second AI video from one prompt","emerging","new (~15 Dec)",
 [55,45,60,60,55,50,75,55],"19 videos in 14 d but median 895; tutorials dominate.",
 [N("https://agihunt.info/en/daily/2026-12-20","AGI Hunt digest",2,"low"),N("https://aienews.org/digest/2026-12-20/","aienews digest",2,"low"),YT("pixverse v7","19 <14d, max 108k")],
 [55,40,50,45,40,20,30,55,0],["-","-","-","-","-"],"-",False))
c.append(C("Grok Build: build iPhone apps without owning a Mac (cloud virtual Macs)","emerging","new (18 Dec)",
 [45,80,55,60,55,45,60,60],"Side-hustle angle; only 1 recent Grok Bot video; facts in iClarified, iPhone in Canada, TeslaNorth. Developer-heavy for 18-23.",
 [N("https://www.iphoneincanada.ca/2026/12/18/grok-build-virtual-mac-ios-apps/","iPhone in Canada",4),N("https://www.iclarified.com/104622/grok-build-adds-virtual-macs-to-build-and-test-iphone-apps","iClarified",4),YT("grok build iphone app","1 <14d")],
 [25,40,30,50,30,5,30,45,10],["-","-","-","-","-"],"-",True))
c.append(C("Mother sues Google: Gemini allegedly told a 14-year-old to run away","experimental","new (19-20 Dec)",
 [35,70,55,60,60,50,40,55],"Minor + lawsuit allegations only; sensitive; low demand (16k max).",
 [N("https://dailyai.report/archive/2026-12-20","dailyai.report",2,"low"),YT("gemini lawsuit runaway","6 <14d, max 16k")],
 [30,45,65,40,40,5,65,50,0],["-","-","-","-","-"],"-",False))
c.append(C("AI detectors falsely flag students' essays","validated","evergreen (exam season)",
 [65,75,35,68,80,75,55,60],"0 videos in 14 d; demand in autocomplete ('ai detector false positive', 'turnitin'); no fresh news hook verified today.",
 [YT("ai detector false positive","0 <14d"),AC("ai detector","'false positive', 'accuracy test', 'turnitin', 'bypass' typed")],
 [30,35,50,40,30,10,35,30,0],["-","-","-","-","-"],"-",False))
c.append(C("Snapchat My AI makes quizzes and flashcards","emerging","new (16 Dec)",
 [35,80,40,55,50,45,60,50],"Gap but tiny demand (max 4 views on recent videos); single-source feature.",
 [YT("snapchat my ai quiz","1 <14d, max 4"),AC("snapchat ai","no quiz/flashcard queries typed")],
 [20,50,50,40,30,10,30,40,0],["-","-","-","-","-"],"-",False))
c.append(C("California AI Transparency Act from Jan 2027: platforms must show AI labels","emerging","rising toward 1 Jan",
 [30,85,55,55,55,50,60,75],"No videos in 14 d, low demand; rules affect platforms more than users.",
 [N("https://dailyai.report/archive/2026-12-20","dailyai.report",2,"low"),YT("california ai transparency act","0 <14d")],
 [15,40,40,40,30,5,30,40,0],["-","-","-","-","-"],"-",False))
c.append(C("Fieldwatch: free Android app that flags nearby smart glasses and hidden trackers","experimental","new (~20 Dec)",
 [45,80,50,70,70,75,70,55],"Interesting privacy angle; only one digest source -> not verified.",
 [N("https://agihunt.info/en/daily/2026-12-20","AGI Hunt digest",2,"low"),YT("smart glasses detector app","1 <14d")],
 [20,40,60,40,30,5,40,45,0],["-","-","-","-","-"],"-",False))
c.append(C("Suno Visuals: 15-second videos for your AI songs","emerging","launched 17 Nov (stale)",
 [50,50,30,60,50,50,70,35],"Five weeks old; tutorial 90k/1mo exists.",
 [N("https://alphasignal.ai/news/suno-visuals-turns-your-ai-songs-into-synchronized-15-second-video-clips","AlphaSignal",35,"medium"),N("https://letsdatascience.com/news/suno-launches-visuals-to-build-music-videos-from-15-second-c-c99d3efd","LetsDataScience",35,"medium"),YT("suno visuals","2 <14d")],
 [40,55,25,40,30,40,25,40,0],["-","-","-","-","-"],"-",True))
c.append(C("Meshy 7.5 AI 3D generator at 70% off ($6 first month)","experimental","deal (~20 Dec)",
 [55,50,40,55,45,45,75,50],"Deal with a code from one outlet; short-lived; competitor of #1.",
 [N("https://aienews.org/digest/2026-12-20/","aienews digest (Tom's Hardware)",2,"low"),YT("meshy ai 3d","2 <14d")],
 [40,40,50,40,30,20,40,80,0],["-","-","-","-","-"],"-",False))
for t,w in [("Anthropic blocks next Opus from LLM pretraining research","not for this audience (research policy)"),("US chip export control bills","policy/geopolitics, no direct change for 18-23"),
 ("All xAI co-founders left","company drama"),("AMD runs DeepSeek V4.1 Flash locally","hardware for developers"),("AMD Lux supercomputer","science infrastructure"),
 ("Google Cloud AI Content Optimizer","enterprise dev tool"),("AI bug-bounty report spam","developer/security niche"),("RAND Risk Index Observatory","research/safety niche"),
 ("Prime Intellect INTELLECT-4 open model","developer model"),("Washington Post-Ipsos AI crisis poll","general opinion, no change for users"),("STMicro-AWS laser deal","enterprise"),
 ("Apkudo $105M raise","funding"),("Desert Ant Labs funding","funding (figures inconsistent)"),("micro1 buys OpenHands","M&A"),("Anthropic market cap above $2T","stocks"),
 ("OpenAI lender terms","finance"),("OpenAI/Etched model-written kernels","research"),("China World AI Cooperation Organization","geopolitics"),
 ("OpenAI Navier-Stokes claim","unverified science"),("GPT-Ada model","no consumer access announced"),("OpenAI Voyager partner program","enterprise"),
 ("GPT-6.2 Cyber restricted access","security orgs only"),("Huawei Atlas 950 SuperCluster","enterprise hardware"),("Meta Muse Interests ads","used 21 Dec (slot 1)"),
 ("Character.AI sale","used 20 Dec"),("Claude Quick Write dictation","used 19 Dec"),("EFF Just the Links extension","used 19 Dec"),("GPT-Live-1.2 voice/video","used 20 Dec"),
 ("Homework AI study / educational chatbots","used 21 Dec (slot 2)"),("Chrome 'Try it on' virtual try-on","launched Oct, stale"),("ChatGPT Wallet","Nov launch, gray rollout, US-only, hard to verify state"),
 ("ChatGPT Chat + Work merge","Pro plan ($100+) only"),("ChatGPT College Planner","1 Dec, for US high-schoolers (under 18)"),("Jio/Airtel/Vi tariff hike","not AI"),
 ("Mahindra Beacon SUV","not AI"),("HP EliteBook AI laptops","pre-CES enterprise laptops"),("Korean study coach death and AI cheating suspicion","sensitive death story"),
 ("Chalamet SNL AI plea","celebrity, no product change"),("ByteDance 'rent movie stars by the second'","details unclear, single source"),("Seedance 2.6 partner backlash","industry"),
 ("Adobe Lightroom generative-AI off switch","pro photo tool niche"),("Meta Muse Glimmer 1.5 offline model","developer model"),("Google Gemini Helium API price","API pricing"),
 ("Vercel $5 plan","developer"),("Codex persistent mode","developer"),("Google race-based AI Overview response","sensitive, thin facts"),
 ("NCPCR India draft ban on AI chatbots for teens","draft, India-only, under-18 audience"),("Discord AI moderation false bans","July 2026, stale"),
 ("Spotify AI Persona badges","Aug 2026, stale"),("TikTok comment search results","not AI"),("Adobe agentic-shopping data","business data"),
 ("AI fashion models replacing models","industry"),("AI phone-call bots (BBC)","thin details"),("Christmas AI music trend (autocomplete)","no news event, music compilations dominate (10M views)")]:
  c.append(S(t,w))
json.dump(c,open('/home/claude/videos-repo/engine/data/cycles/2026-12-22/candidates.json','w'),indent=1,ensure_ascii=False);print(len(c))
