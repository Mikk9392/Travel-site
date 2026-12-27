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
c.append(C("ChatGPT sound generation (23-24 Dec): type a sound and it makes sound effects, ambience, instrumental music and synthetic speech, timed to moments in your clip; tweak with follow-ups (louder, later); on every paid plan from Go ($8/mo US) up, web + desktop only, Work mode with higher reasoning; catch: no songs/singing/lyrics, no artist styles, no voice cloning, can't edit your own audio; free plan excluded","emerging","new (rolling out from 24 Dec), early tutorials 2 days old",
 [80,70,84,76,72,70,86,80],
 "Demand: comp 'chatgpt sound generation' Paul J Lipsky 168.7k in 2 d, Busy Works Beats 58k in 2 d, 'chatgpt sound effects' xQc 189.7k (2 wk, testing AI SFX); autocomplete 'ai free' -> 'ai free ambience', 'ai free background music', 'ai free beat' (creators look for free sound). Gap: 12 videos <14 d but median 131 views; the hits are long tutorials/hype - no short explainer of who gets it (Go $8, not free), web/desktop + Work mode only and what it refuses. Momentum: OpenAI launch 23-24 Dec, covered by TNW, Neowin, Android Headlines, Arageek, Data Studios. Retention: 3 concrete beats + a catch. Comments: 'what sound would you make first?'. Save: how-to steps. Share: creator friends who edit TikToks. Visual: a physical mixing desk whose channels light up/move as sounds are generated. Timing: holiday editing season (recaps).",
 [N("https://neowin.net/news/openai-brings-sound-generation-to-chatgpt-and-codex-for-all-paid-users","Neowin",3,"high","all paid plans incl. Go; web+desktop; Work with higher reasoning, not Instant; no API; set when sounds play, adjust with follow-ups (F1 example); no songs/lyrics/singing, no artist style, no voice cloning, no audio input"),
  N("https://www.androidheadlines.com/2026/12/chatgpt-codex-sound-generation-paid-plans.html","Android Headlines",3,"high","Go/Plus/Pro/Business/Enterprise/Edu, free excluded; no published limits/length; SynthID watermark; same can't-do list"),
  N("https://thenextweb.com/news/openai-chatgpt-codex-sound-generation-effects","The Next Web",3,"high","paid from Go up; Work + higher reasoning; web/desktop; time to a moment (thunder after lightning); no songs with vocals, no style copy, no voice clone, can't edit uploaded audio; SynthID"),
  N("https://www.arageek.com/en/chatgpt-and-codex-can-now-turn-written-prompts-into-layered-stereo-sound","Arageek",3,"medium","usage limits from existing plan allowances, no separate add-on; follow-up fixes volume/timing; rain/creaking door examples"),
  N("https://www.datastudios.org/post/chatgpt-codex-sound-generation-paid-plans-go-plus-pro-synthid","Data Studios",4,"medium","Sound System Card 23 Dec; on by default for eligible users; limits not published"),
  N("https://www.macrumors.com/2026/01/16/chatgpt-go-now-available-worldwide/","MacRumors",345,"high","Go = $8/month in US"),
  N("https://www.neowin.net/news/chatgpt-go-goes-global-affordable-ai-access-for-8month/","Neowin",345,"high","Go $8/month"),
  YT("chatgpt sound generation","12 <14d, median 131, max 168.7k (2 d, long tutorial)"),YT("chatgpt sound effects","9 <14d, xQc 189.7k"),YT("ai sound effects generator","0 <14d; ElevenLabs SFX 15.6M (1 y)"),
  AC("ai free","'ai free ambience', 'ai free background music', 'ai free beat'")],
 [35,15,10,40,35,10,20,35,0],
 ["\"ChatGPT can make the sound effects for your videos now\"","see what $8 gets you vs free","what sound would you make first / is $8 worth it","how-to + limits list","send to the friend who edits TikToks"],
 "walnut 3-channel mixing desk: faders rise when ChatGPT makes each sound; laptop shows a clip timeline with sound markers",True,
 gap="no Short explains plan/limits/refusals; top results long-form",dem="168.7k in 2 d; xQc 189.7k; free-sound autocomplete",comp="12 videos <14d, median 131"))
c.append(C("Windows 11 Paint + Notepad AI now needs a Microsoft account + Microsoft 365 subscription (Image Creator, Write/Rewrite/Summarize); Generative Erase + Remove background stay free; Copilot+ PCs run Notepad tools locally","emerging","reported 22-24 Dec",
 [52,82,50,62,66,58,72,55],"Demand: 'microsoft paint ai' max 236 views <14 d, 'windows 11 ai paywall' -> debloat videos 56k (2 d) - interest in removing AI, not this change. Gap: almost no videos. Momentum: Windows Latest 22/24 Dec + Tom's Hardware (via Rio Rundown) 26 Dec. Students use Windows daily, but Paint AI use is niche.",
 [N("https://www.windowslatest.com/2026/12/22/paint-and-notepad-have-been-account-free-since-windows-1-0-but-windows-11-now-wants-a-microsoft-account-before-you-can-use-their-ai-tools/","Windows Latest",5,"high","Image Creator: account + M365 sub; Erase/Remove bg free; Notepad writing tools sub; Copilot+ local"),
  N("https://riorundown.substack.com/p/ai-news-dec-26-2026-ai-products-security","Rio Rundown (Tom's Hardware)",1,"medium","M365 from $9.99/mo; 60 tokens/month no rollover (only this source)"),
  YT("microsoft paint ai","2 <14d max 236"),YT("windows 11 ai paywall","debloat 56k")],
 [10,40,30,30,30,5,25,40,0],["\"Paint now wants a subscription?\"","what stays free","do you even use Paint AI","workaround to hide it","Windows friends"],"old-school Paint canvas on a laptop, brush/eraser props",True,
 gap="near empty",dem="low-moderate",comp="2 videos <14d max 236"))
c.append(C("Gemini Helium replaces Hydrogen (18 Dec): free users get it only via Auto, AI Plus can pick it + thinking level; 40% fewer output tokens; limits drain faster on bigger models","validated","rolling out since 18 Dec",
 [72,35,62,55,55,50,55,50],"Demand: 'gemini helium' 19 videos <14 d, AI Revolution 248k (6 d), 'gemini free model' Jeff Su 1.05M (2 wk). Gap: already covered by many mid-size channels; free-user angle exists (Paul Lipsky 'Gemini's free agent' 413k). Momentum flattening after 9 days.",
 [N("https://www.notebookcheck.net/Gemini-Helium-replaces-Hydrogen-What-free-and-AI-Plus-users-get.1483508.0.html","Notebookcheck",8,"high",""),N("https://www.androidheadlines.com/2026/12/google-launches-gemini-helium-replaces-hydrogen.html","Android Headlines",9,"high",""),YT("gemini helium","19 <14d max 248k")],
 [65,40,20,40,40,5,25,50,0],["-","-","-","-","-"],"-",True,gap="low-medium",dem="248k/1.05M",comp="19 videos <14d"))
c.append(C("Defilade: AI-assisted solo-dev RTS topped Steam sellers at launch (15 Dec) despite AI disclosure; 16k peak players; AI for some text/buildings/FX, humans for models/voices/music","validated","12 days old",
 [86,25,55,70,82,70,65,40],"Demand: Asmongold 2.17M/1.21M/2.30M on AI Steam games (5-13 d). Gap: saturated by big gaming channels. Facts: rank (#1 vs #3 vs #5 non-F2P) and price ($18 vs $19) and reviews (Very Positive vs 79%) disagree across sources.",
 [N("https://9to5windows.com/defilade-ai-disclosure-cant-hold-back-streams-top-seller/","9to5Windows",10,"medium","#1 best sellers, $18, Very Positive"),N("https://pro-gamer.gg/defilade-steam-top-sellers-ai/","Pro-Gamer",11,"medium","#5 overall / #1 paid, $19, 79%"),N("https://fourweekmba.com/ai-assisted-rts-defilade-hits-no-3-on-steam-15868-players/","FourWeekMBA",12,"medium","#3, $19"),YT("steam ai games","9 <14d, 4 >100k, Asmongold 2.3M")],
 [80,45,50,45,40,15,30,45,20],["-","-","-","-","-"],"-",False,gap="low",dem="2.3M",comp="saturated"))
c.append(C("Pangram 4.2 AI-text detector (23 Dec): claims fewer misses on GPT-6.3 Astra (7.1% -> 2.2%) and <1 in 10,000 false positives; independent 2025 test found ~2% for older model","emerging","new (23-24 Dec)",
 [58,68,45,60,70,58,50,55],"Demand: autocomplete 'ai detector false positive', 'ai detector bypass', 'ai detectors don't work'; 'ai detector' best video 30k <14 d. Gap: 'pangram ai detector' max 6.5k <14 d. But all accuracy numbers are company-reported; risk of implying detectors are reliable.",
 [N("https://siliconangle.com/2026/12/24/ai-generated-text-detector-pangram-releases-improved-system-to-catch-newest-frontier-models/","SiliconANGLE",3,"high",""),N("https://www.pangram.com/research/model-card/pangram-4-2","Pangram (company)",4,"low","self-reported"),N("https://riorundown.substack.com/p/ai-news-dec-26-2026-ai-products-security","Rio Rundown (FourWeekMBA)",1,"medium","23% missed on legal opinions"),YT("pangram ai detector","7 <14d max 6.5k"),AC("ai detector","false positive / bypass / don't work")],
 [35,35,60,35,35,5,55,40,0],["-","-","-","-","-"],"-",False,gap="medium-high",dem="autocomplete + 30k",comp="7 videos max 6.5k"))
c.append(C("Spotify plans AI remix/cover feature as $4-5 add-on (early 2027, unconfirmed); remixes can't be exported to TikTok/Reels","experimental","report 16 Dec",
 [70,60,45,60,70,60,60,40],"Price and date unconfirmed (Digital Trends says rumored); single detailed source.",
 [N("https://www.digitaltrends.com/home-theater/spotify-announced-ai-remix-feature-without-knowing-how-to-make-it-work/","Digital Trends",11,"medium",""),N("https://heise.de/-11303780","heise",30,"high","AI remixes announced")],
 [40,40,75,40,40,30,50,40,0],["-","-","-","-","-"],"-",False,gap="medium",dem="autocomplete 'spotify ai cover'",comp="-"))
c.append(C("OpenAI GPT-Ada (Voyager preview): AI builds editable 3D animations/worlds; only selected studios","experimental","previewed ~20-24 Dec",
 [62,40,55,55,50,50,80,40],"Not available to viewers; 'openai 3d animation' dominated by OpenAI's own 3.5M launch video and Higgsfield 860k.",
 [N("https://openai.com/index/animating-worlds/","OpenAI",5,"high",""),N("https://www.technobezz.com/news/openai-previews-gpt-ada-editable-animation","Technobezz",4,"medium",""),YT("openai 3d animation","12 <14d, 6 >100k")],
 [65,40,30,60,40,10,30,50,0],["-","-","-","-","-"],"-",False,gap="low",dem="high but saturated",comp="-"))
c.append(C("Meta Muse Network (21 Dec): your Muse agent coordinates with friends' Muses; shareable Muse spaces","emerging","new",
 [65,40,55,55,60,55,60,45],"Unbox Therapy 'How much can Meta Muse do' 1.09M (12 d); 15 Muse videos <14 d. We covered Muse Interests (21 Dec) and Muse Video 2 (18 Dec) - Muse fatigue.",
 [N("https://campaignme.com/ai-platform-updates-you-need-to-know-from-december-2026/","Campaign ME",3,"medium",""),N("https://momenticmarketing.com/ai-updates?month=2026-12","Momentic",6,"medium",""),YT("meta muse network","15 <14d")],
 [55,35,45,45,40,10,30,45,0],["-","-","-","-","-"],"-",False,gap="medium",dem="1.09M",comp="15 videos"))
c.append(C("ChatGPT merges Chat and Work into one thread with shared limits (Pro first)","emerging","rolling out ~Dec 20-26",
 [48,55,50,45,40,35,40,45],"Mostly paid Pro users at first; abstract UI change; low youth relevance.",
 [N("https://neowin.net/news/openai-merges-chat-and-work-into-a-single-chatgpt-experience","Neowin",3,"high",""),N("https://cryptobriefing.com/openai-merges-chat-work-chatgpt-pro/","Crypto Briefing",3,"medium","")],
 [40,40,40,30,30,5,30,50,0],["-","-","-","-","-"],"-",False,gap="medium",dem="low",comp="-"))
c.append(C("OpenAI explains how ChatGPT search ranks results using your memory/personal context","experimental","help article ~25 Dec",
 [45,65,40,50,55,50,45,40],"Low demand ('chatgpt search personalized' 7.3k SEO video); overlaps our 18 Dec ChatGPT memory video.",
 [N("https://help.openai.com/en/articles/20001763-chatgpt-search-recommendation-ranking-and-personalization","OpenAI Help",2,"high",""),N("https://seroundtable.com/openai-chatgpt-search-ranks-web-results-42844.html","SE Roundtable",2,"medium",""),YT("chatgpt search personalized","1 <14d 7.3k")],
 [30,40,35,35,40,5,30,40,0],["-","-","-","-","-"],"-",False,gap="medium",dem="low",comp="-"))
c.append(C("AI job interviews: 42% of applicants did one in 12 months, 81% rejected without talking to a human (Greenhouse, UK/IE)","validated","evergreen, report Nov",
 [88,25,45,70,80,72,55,40],"Huge demand (Graham Raabe 7.8M, Tyler vs AI 3.3M) but saturated; numbers are UK/Ireland and from Nov (single report).",
 [N("https://techradar.com/pro/neither-side-thinks-hiring-is-working-gen-z-job-seekers-are-rewriting-their-cvs-as-theyre-worried-about-sounding-like-ai-and-they-arent-alone","TechRadar Pro",56,"high",""),YT("ai job interview","5 <14d, 7.8M top")],
 [85,40,45,40,40,5,30,30,0],["-","-","-","-","-"],"-",False,gap="low",dem="7.8M",comp="saturated"))
c.append(C("Roblox Build: make a Roblox game by typing a prompt (US rollout, global planned) + backlash","validated","Nov-Dec",
 [85,30,50,70,75,65,75,45],"Demand huge (SSundee 569k, FoltynPlays 403k <14 d) but saturated by Roblox creators; audience skews younger than 18-23.",
 [N("https://beebom.com/roblox-build-ai-tool-launches-in-the-us/","Beebom",20,"medium",""),N("https://www.dexerto.com/roblox/roblox-faces-backlash-over-ai-tool-that-lets-players-create-games-with-text-prompts-3435204/","Dexerto",18,"medium",""),YT("roblox build ai","18 <14d, 6 >100k (26 Dec)")],
 [85,45,40,50,40,20,30,40,0],["-","-","-","-","-"],"-",False,gap="low",dem="569k",comp="saturated"))
c.append(C("Nearly 50% of new Steam games in 2026 openly disclosed AI use","validated","report 3 Dec",
 [62,40,35,55,65,55,50,35],"24 days old; single-dataset stat; overlaps Defilade story.",
 [N("https://www.techpowerup.com/355452/nearly-50-of-all-new-steam-games-released-in-2026-openly-used-ai","TechPowerUp",24,"high",""),N("https://dexerto.com/gaming/almost-half-of-all-new-steam-games-use-ai-now-3423933","Dexerto",23,"medium","")],
 [60,55,40,35,35,5,30,40,0],["-","-","-","-","-"],"-",False,gap="medium",dem="medium",comp="-"))
c.append(C("Nvidia Nano Code2Video: open-source agents build editable 3D films in Blender","experimental","new 25-26 Dec",
 [25,70,40,45,35,35,75,40],"Developer tool; 'nvidia code2video' max 349 views - no demand from 18-23.",
 [N("https://ai.info/news/nvidia-nano-code2video-editable-3d-films","ai.info",2,"medium",""),YT("nvidia code2video","9 <14d max 349")],
 [20,40,40,50,40,5,30,40,0],["-","-","-","-","-"],"-",False,gap="high",dem="none",comp="-"))
c.append(C("ChatGPT dots on Apple Watch","emerging","17 Dec",
 [60,30,40,45,40,40,60,35],"OpenAI's own video 677k; dots covered twice by us (6 Dec); Apple Watch niche for 18-23.",
 [N("https://momenticmarketing.com/ai-updates?month=2026-12","Momentic",10,"medium",""),YT("chatgpt apple watch","OpenAI 677k")],
 [60,50,30,40,40,5,30,45,0],["-","-","-","-","-"],"-",False,gap="low",dem="677k",comp="-"))
c.append(C("Claude saved logins (beta) - Claude signs in to sites during browser tasks","emerging","18 Dec",
 [35,60,35,45,50,45,45,40],"Low demand (max 65 views <14 d, 26 Dec cycle); already ranked #3 yesterday and passed.",
 [N("https://momenticmarketing.com/ai-updates?month=2026-12","Momentic",9,"medium",""),YT("claude saved logins","26 Dec: max 65")],
 [30,40,35,40,40,5,30,40,0],["-","-","-","-","-"],"-",False,gap="high",dem="low",comp="-"))
c.append(C("Anghami x Gemini: 'Discover more with Gemini' after your end-of-year music recap","experimental","Dec",
 [30,60,35,45,40,45,55,40],"MENA-only music app; single source.",
 [N("https://campaignme.com/ai-platform-updates-you-need-to-know-from-december-2026/","Campaign ME",3,"medium","")],
 [20,40,60,40,40,10,30,50,0],["-","-","-","-","-"],"-",False,gap="high",dem="none",comp="-"))
c.append(C("ChatGPT ads now sold in 44 countries via Aleph reseller (ads in free/Go ChatGPT)","validated","Dec reseller deal; ads in 89 markets since Oct",
 [55,40,35,50,60,50,45,35],"Not new for users (ads live since Oct in 89 markets); 'chatgpt ads' videos are advertiser how-tos.",
 [N("https://campaignme.com/ai-platform-updates-you-need-to-know-from-december-2026/","Campaign ME",3,"medium",""),N("https://www.ghacks.net/2026/10/22/openai-expands-chatgpt-ads-to-26-more-countries-bringing-availability-to-89-markets/","gHacks",66,"medium",""),YT("chatgpt ads","2 <14d max 9k")],
 [40,50,40,30,40,5,40,40,0],["-","-","-","-","-"],"-",False,gap="medium",dem="autocomplete 'chatgpt ads'",comp="-"))
c.append(C("Microsoft 365 Personal holiday deal + AI credits: is the subscription worth it for students","experimental","holiday",
 [40,50,30,40,45,40,40,40],"Promo-like; prices vary by region; overlaps Paint/Notepad candidate.",
 [N("https://www.windowslatest.com/2026/12/22/paint-and-notepad-have-been-account-free-since-windows-1-0-but-windows-11-now-wants-a-microsoft-account-before-you-can-use-their-ai-tools/","Windows Latest",5,"high","$99.99 -> $69.99 first year offer")],
 [40,50,60,30,40,5,50,70,0],["-","-","-","-","-"],"-",False,gap="-",dem="low",comp="-"))
c.append(C("AI-made lawyer citations: FTX lawyer filed 5 wrong AI citations (Dec 18)","experimental","Dec 18-26",
 [45,50,40,55,55,50,40,40],"Classic 'check your AI sources' lesson for students, but story is about a lawyer; repeats earlier hallucination angles.",
 [N("https://riorundown.substack.com/p/ai-news-dec-26-2026-ai-products-security","Rio Rundown (ETLegalWorld)",1,"medium","")],
 [50,40,50,30,40,5,30,40,20],["-","-","-","-","-"],"-",False,gap="-",dem="-",comp="-"))
for t,w in [("New York data-center renewable law","policy/infrastructure"),("InclusionAI Ling-3.3-flash","developer model"),("India AI law consultation","policy"),("PaperCut AI-generated attacks","IT admin security"),
 ("Quesma backdoored Qwen model","developer security research"),("vLLM 0.36.0","developer infra"),("GMO PSYONIC hand Japan","robotics B2B"),("Sakana AI NEDO pact","research/industry"),
 ("Muse Video 2 ad demo recirculates (404 Media)","overlaps 18 Dec Muse Video 2 video; single source"),("Japan forum: AI agent shopping errors","policy white paper"),("BAAI BrainToken","research"),
 ("Actively AI ACT-1 sales model","enterprise"),("Vercel adds GLM 5.4","developer"),("Intel Open Image Denoise 3","developer"),("Medical Tribune AI drug info","doctors only"),("China AI cloud market +123%","industry stat"),
 ("Trump AI chip bill / China rare earths","geopolitics"),("AMD vs Nvidia stock","stocks - excluded by audience rule"),("AMD Q3 results","finance"),("Ampixa TTS in a QR code","curiosity, single source"),
 ("Amazon lets AI shopping assistants in (FT)","paywalled, unverifiable"),("Nurses vs Palantir AI scheduling","workplace, not 18-23 tool"),("South Korea customs AI-assisted breach","breach, AI link unverified"),
 ("Debian Anacron backdoor","not AI"),("Ukraine AI drafts traffic rulings","policy pilot, no start date"),("China national AI law review 28-31 Dec","policy, drafts undisclosed"),
 ("UK tribunal AI guidance","legal niche"),("RSIBench","research benchmark"),("Claude Code YouTube Shorts agent (TDS)","developer story"),("OpenAI agents virtual wedding / EIM-1","screened 26 Dec: saturated"),
 ("RSI-Galaxy (KlingAI)","research"),("AI pace-quitting researchers","industry"),("China data rules for AI training","policy, Q1 2027"),("3DGameAgentBench","research"),
 ("Google AI Mode restaurant booking UAE","UAE only"),("ArabyAds ChatGPT ads partner","advertiser B2B"),("Snap Winter Village AR shopping","luxury brand promo, not AI news"),
 ("ChatGPT for Marketing / Financial Services plugins","business"),("Claude file transfers to apps","minor"),("ChatGPT Wrapped 2026","autocomplete only - no verified official feature found"),
 ("Science study: chatbots drop safe answers","used 26 Dec slot 1"),("Meta glasses banned in Netherlands","used 26 Dec slot 2"),("Discord messages on Google","used 25 Dec"),("Snapchat Camera Roll understanding","used 25 Dec"),
 ("Gemini Agent free","used 15 Dec"),("ChatGPT Skydive","used 16 Dec"),("Google Lyria 4","used 17 Dec - also sound topic; different product"),("Instagram AI label rule","used 22 Dec")]:
  c.append(S(t,w))
json.dump(c,open('/home/claude/videos-repo/engine/data/cycles/2026-12-27/candidates.json','w'),indent=1,ensure_ascii=False)
print(len(c),sum(1 for x in c if x.get('screened')))
