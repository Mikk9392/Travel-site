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
c.append(C("AI-written CVs are pushing hiring back to the pre-internet era (MIT 'Adversarial Hiring' paper, Bloomberg 17 Dec): ~40% of new LinkedIn profile text is AI-written; online applications fell from 72% of hires (2023) to 59% (2026); employers lean on referrals + credentials - about one-fifth of the entry-level hiring drop vs experienced; twist: 9 in 10 US employers think they turned away REAL candidates whose applications seemed AI (Greenhouse)","validated","Bloomberg 17 Dec, re-covered 22 Dec; first-job season (Jan applications)",
 [88,80,62,82,84,82,74,70],
 "Demand: comp 'ai resume hiring' -> Damon Cassidy 'AI Hiring Has Completely BACKFIRED' 2.33M views in 11 d; 'ai job interview' median 337k (Graham Raabe 7.8M); autocomplete 'ai resume screening', 'ai resume builder free', 'ai job application'. Gap: only 1 video <14 d for 'ai resume hiring', 'linkedin ai written' max 13 views <14 d, 'ai cover letter employers' 2 videos max 11 views - nobody explains the MIT numbers (40% / 72->59% / referrals). Momentum: Bloomberg 17 Dec, MIT News clip, Crypto Briefing 22 Dec, Stealth Agents 16 Dec, Fast Company 11 Dec; Greenhouse 19 Nov. Retention: 3 hard numbers + a twist that hits the viewer's own CV. Comments: 'have you been ghosted?'. Save: practical. Share: friends job hunting. Visual: a paper CV that multiplies into identical copies, a hiring tray that empties, a handshake/referral card. Timing: January application season for students/grads.",
 [N("https://www.thestar.com.my/tech/tech-news/2026/12/18/ai-writtenresumes-cover-letters-send-hiring-back-to-pre-internet-age","The Star (Bloomberg, Matthew Boyle)",10,"high","40% of new LinkedIn text AI-written; ~10,000 firms (12% of US employment); one-fifth of entry-level vs experienced drop; referrals+credentials; Google/L'Oreal/McKinsey in-person; Greenhouse 9 in 10"),
  N("https://news.mit.edu/news-clip/bloomberg-266","MIT News (clip of Bloomberg)",11,"high","soft signals weaker; credentials+referrals; one-fifth; 'back toward pre-internet practices'"),
  N("https://cryptobriefing.com/mit-ai-profiles-entry-level-hiring-slowdown/","Crypto Briefing",6,"medium","40% LinkedIn text; 20% of entry-level decline; online applications 72% of hires 2023 -> 59% 2026; experience/credentials/referrals"),
  N("https://stealthagents.com/news/ai-written-job-applications-push-employers-back-to-referrals","Stealth Agents",12,"medium","nearly 40%; one-fifth since 2023; 72% -> 59% (Glassdoor); paper dated 7 Dec; Fast Company 11 Dec"),
  N("https://emergent.sh/news/mit-paper-ai-resumes-push-employers-person-hiring","Emergent",11,"medium","working paper, not peer reviewed; 700k Glassdoor reports"),
  N("https://www.greenhouse.com/newsroom/nine-in-ten-employers-believe-theyve-turned-away-real-candidates-as-ai-floods-job-applications","Greenhouse (press release)",39,"high","90% of US employers (n=568) believe they turned away real candidates because applications seemed fake/AI; 57% of changers added a human interview"),
  N("https://www.hrgrapevine.com/content/article/2026-11-27-nearly-9-in-10-employers-fear-theyve-rejected-genuine-candidates-amid-ai-applications-flood","HR Grapevine",31,"medium","nearly 9 in 10 employers fear they rejected genuine candidates"),
  YT("ai resume hiring","1 <14d: Damon Cassidy 2.33M (11 d)"),YT("linkedin ai written","1 <14d, 13 views"),YT("ai cover letter employers","2 <14d max 11 views"),YT("ai job interview","4 <14d, 2 >100k; median 337k"),
  AC("ai resume","'ai resume screening', 'ai resume builder free', 'ai resume tips'"),AC("ai job","'ai job interview', 'ai job application', 'ai job search'")],
 [30,15,20,40,25,5,20,25,0],
 ["\"Your AI-written CV might be why nobody calls back\"","3 numbers that explain their own job search","has AI got you ghosted? / do you write your CV with AI","practical takeaway before applying","send to the friend applying for jobs"],
 "a printed CV on the walnut desk that multiplies into a stack of identical copies, a wooden 'HIRED VIA' tray whose pile shrinks, laptop with a LinkedIn-like profile where lines get an 'AI-written' highlight, the CV folds into a small referral card",True,
 gap="no Short explains the MIT numbers; 'linkedin ai written' / 'ai cover letter employers' near-empty in 14 d",dem="2.33M in 11 d (AI hiring backfired), job-interview AI median 337k",comp="1 recent video in 'ai resume hiring'"))
c.append(C("Claude builds custom phone home-screen widgets from a prompt (beta 14 Dec; Lock Screen/Control Center/Action button on iPhone ~23 Dec); paid only (Pro/Max/Ultra), refresh 15-60 min, counts against usage, max 30 Claude calls/day per widget","validated","launched 14 Dec, Wired review 27 Dec",
 [82,40,55,70,62,60,88,45],"Demand: Claude's own 'Introducing widgets on iOS' 2.23M in 13 d, Android 307k, Brock Mesarich 161k. Gap: weak - 20 videos <14 d, 3 >100k, Claude's own ad dominates. Momentum: TestingCatalog 14 Dec, Android Headlines 15 Dec, Digital Trends 23 Dec, Wired 27 Dec. Visual: phone home screen = perfect, but 3rd Claude topic in a week (3D Builds 22 Dec, math 24 Dec).",
 [N("https://www.testingcatalog.com/claude-builds-custom-home-screen-widgets-on-ios-and-android/","TestingCatalog",14,"medium","Pro/Max/Ultra; iOS 26.4/Android 12; 30 calls/day; 15-60 min"),N("https://www.androidheadlines.com/2026/12/claude-custom-home-screen-widgets-ios-android.html","Android Headlines",13,"high","paid; beta; 7-day pause"),N("https://digitaltrends.com/computing/claude-ai-can-now-make-any-widget-on-your-phone-with-new-update","Digital Trends",5,"high","Lock Screen/Control Center/Action button"),N("https://www.wired.com/story/its-official-im-a-widget-guy-now-anthropic-claude/","Wired",1,"high","review"),
  YT("claude widgets","20 <14d, 3 >100k, max 2.23M (Claude official)")],
 [70,20,15,40,30,10,20,40,0],["home screen made by typing","see the widgets","which widget would you make","examples","to iPhone friends"],"phone home screen where widgets assemble",True,used=False,gap="low - official ad + 20 videos",dem="2.23M official",comp="saturated"))
c.append(C("Over half of new Steam games now disclose generative AI: 5,253 releases in Nov 2026, 2,790 (~53%) with an AI disclosure (SteamDB); AI-assisted games topping charts (Asmongold 'An AI game just blew up on Steam' 2.17M)","validated","Dec 1-3 stats, chart hits Dec 15-22",
 [80,62,50,70,82,70,70,45],"Demand: 'steam ai games' Asmongold 2.17M (10 d) + 1.24M (6 d). Gap: stat videos few ('half of steam games ai' 0 results). Momentum: stat is 4 weeks old. Facts: 53% only via Notebookcheck (SteamDB) + TechPowerUp headline ('nearly 50% of 2026 releases') - two different numbers, would need SteamDB check.",
 [N("https://www.notebookcheck.net/Steam-saw-over-5000-new-game-releases-in-November-more-than-in-any-previous-month-and-over-half-disclosed-AI-usage.1464611.0.html","Notebookcheck",27,"high","5,253 / 2,790 / 53% (SteamDB)"),N("https://www.techpowerup.com/355452/nearly-50-of-all-new-steam-games-released-in-2026-openly-used-ai","TechPowerUp",25,"high","nearly 50% of 2026 releases (headline)"),YT("steam ai games","6 <14d, Asmongold 2.17M")],
 [40,30,55,40,30,10,30,40,30],["half of Steam is AI?","gamer identity","AI games: play or skip?","-","gamer friends"],"a shelf of game boxes where half get an AI sticker",False,gap="medium",dem="Asmongold 2.17M",comp="-"))
c.append(C("Paradox Interactive (EU5, Stellaris) tells staff generative AI use is mandatory; devs speak out","emerging","18-27 Dec",
 [60,68,72,58,80,58,50,70],"Demand: 'Paradox's AI Controversy just got... Awkward?' 67.8k in 17 h. Gap: few videos. Gaming audience but studio-workplace story; strategy-game fans skew older.",
 [N("https://techpowerup.com/355932/paradox-interactive-leans-into-generative-ai-and-refusing-has-consequences","TechPowerUp",10,"high",""),N("https://notebookcheck.net/Paradox-wanted-to-save-jobs-with-AI-now-employees-are-speaking-out.1482610.0.html","Notebookcheck",2,"high",""),N("https://godisageek.com/2026/12/paradox-studios-ai-use/","GodisaGeek",3,"medium",""),YT("steam ai games","JumboPixel 67.8k in 17 h")],
 [30,30,40,50,40,10,30,50,10],["'refusing has consequences'","what devs say","boycott or not?","-","gamer friends"],"game box + memo",False,gap="medium-high",dem="67.8k/17h",comp="few"))
c.append(C("Grok 4.8 beta 'shortly after Christmas' (Musk): 1.8T-parameter model; 3.6T model training ~20 days","emerging","announced 26-27 Dec",
 [60,50,62,48,55,40,45,55],"Demand: 'grok 4.8' 14 videos <14 d, max 151k. Facts are Musk claims only, no release yet; nothing changes for users today.",
 [N("https://www.livemint.com/technology/elon-musk-reveals-grok-4-8-upgrade-and-new-3-6t-ai-model-says-training-will-take-around-20-days-11798381880699.html","LiveMint",1,"medium",""),N("https://forklog.com/en/musk-revises-grok-4-8-plans-announces-beta-version/","ForkLog",2,"medium",""),YT("grok 4.8","14 <14d max 151k")],
 [50,30,70,30,40,5,50,60,70],["-","-","-","-","-"],"-",False,gap="medium",dem="151k",comp="14 videos"))
c.append(C("'Slop Sans' font flags AI-style cliches as you type (free font, no app)","experimental","viral ~8-27 Dec",
 [55,58,55,55,55,62,72,50],"Demand: 'Why This Font Is Everywhere' 277k (8 d) - may be a different font; 'slop sans' otherwise tiny. Sources disagree what Slop Sans is (Digital Trends: cliche-flagging font; Design Compass: font made from misaligned AI-image text).",
 [N("https://www.digitaltrends.com/computing/spellcheck-for-ai-slop-is-here-and-its-just-a-font/","Digital Trends",1,"high","flags cliches"),N("https://designcompass.org/en/2026/12/11/mixfont-slop-sans-ai-typeface/","Design Compass",17,"medium","typeface from AI image text - conflicting description"),YT("slop sans font","3 <14d")],
 [40,30,60,30,40,10,30,50,0],["-","-","-","-","-"],"-",False,gap="?",dem="weak",comp="-"))
c.append(C("YouTube ambient/lo-fi creators now advertise 'NO AI' as a selling point","validated","Fast Company 27 Dec",
 [64,55,50,58,66,58,70,50],"Demand: '[NO AI]' playlists 354k-2.4M. Gap: no explainer <14 d. Overlaps 24 Dec 'Gen Z refuses AI content' angle.",
 [N("https://www.fastcompany.com/91661827/youtube-ambient-music-scene-ai-pushback","Fast Company",1,"high",""),N("https://futurism.com/youtube-playlists-no-ai","Futurism",30,"high",""),YT("no ai music youtube","1 <14d; [NO AI] playlists 354k-2.4M")],
 [40,20,30,30,30,20,20,40,0],["-","-","-","-","-"],"-",False,gap="medium",dem="playlists",comp="-"))
c.append(C("Actress behind viral AI avatar 'Emma' says she licensed her face/voice, not sold it","validated","TNW 27 Dec; viral early Dec",
 [70,50,35,62,70,60,50,35],"Demand: Kai Cenat 1.9M (3 wk), Fox 464k. Story peaked 3-4 weeks ago; 0 videos <14 d for 'emma ai avatar'. Person-centred.",
 [N("https://thenextweb.com/news/emma-ai-avatar-actress-courtney-goffney-licence","TNW",1,"high",""),N("https://newsweek.com/ai-emma-courtney-goffney-viral-nuance-labs-nora-12788135","Newsweek",20,"high",""),YT("emma ai avatar","0 <14d")],
 [40,60,30,40,40,30,30,50,60],["-","-","-","-","-"],"-",False,gap="-",dem="old peak",comp="-"))
c.append(C("Instagram tests AI song creation inside DMs (lyrics + genre -> Meta AI track)","experimental","test spotted Oct, reported ~25 Dec",
 [55,78,40,55,60,58,72,40],"Not launched: test only, single article (MAG The Weekly) citing a creator's screenshots; can't verify 2 sources.",
 [N("https://magtheweekly.com/detail/28157-instagram-introduces-ai-song-creation-directly-in-chats","MAG The Weekly",3,"low","testing, no launch date"),YT("instagram ai song","0 relevant <14d")],
 [20,30,80,30,40,20,60,50,0],["-","-","-","-","-"],"-",False,gap="high",dem="?",comp="-"))
c.append(C("Engadget guide: ChatGPT security settings to change (memory, personalised ads, location, connected apps)","validated","27 Dec guide",
 [55,62,35,60,50,60,55,40],"Evergreen guide, not news; overlaps our 18 Dec memory video. 'chatgpt privacy settings' 0 videos <14 d.",
 [N("https://www.engadget.com/2354318/important-chatgpt-security-settings-should-be-using/","Engadget",1,"high",""),N("https://help.openai.com/en/articles/20001488-privacy-center-in-chatgpt","OpenAI Help",30,"high",""),YT("chatgpt privacy settings","0 <14d")],
 [30,30,20,30,40,10,20,30,0],["-","-","-","-","-"],"-",False,gap="medium",dem="low",comp="-"))
c.append(C("AI job interviews: 42% of applicants did one in 12 months; 81% rejected without talking to a human (Greenhouse UK/IE)","validated","report Nov",
 [82,40,40,72,80,70,65,35],"Demand huge (Graham Raabe 7.8M, Tyler vs AI 3.3M) but saturated, and UK/IE data from Nov. Partly folded into the AI-CV pick.",
 [N("https://techradar.com/pro/neither-side-thinks-hiring-is-working-gen-z-job-seekers-are-rewriting-their-cvs-as-theyre-worried-about-sounding-like-ai-and-they-arent-alone","TechRadar",57,"high",""),N("https://www.greenhouse.com/newsroom/nine-in-ten-employers-believe-theyve-turned-away-real-candidates-as-ai-floods-job-applications","Greenhouse",39,"high",""),YT("ai job interview","4 <14d, median 337k")],
 [75,20,20,30,30,5,20,40,0],["-","-","-","-","-"],"-",False,gap="low",dem="7.8M",comp="saturated"))
c.append(C("Claude Saved Logins beta: Claude stores passwords and signs in for you (US paid)","emerging","~25 Dec",
 [30,72,45,55,52,40,58,45],"Demand very weak ('claude saved logins' 8 videos <14 d, max 74 views); paid US only; 3rd Claude topic this week.",
 [N("https://thenextweb.com/news/claude-saved-logins-passwords-sign-in-anthropic","TNW",3,"high",""),YT("claude saved logins","8 <14d max 74")],
 [20,40,30,40,40,5,30,40,0],["-","-","-","-","-"],"-",False,gap="high",dem="none",comp="-"))
c.append(C("Meta rolls out Muse beta on its AI glasses","emerging","Dec",
 [58,45,48,50,50,45,60,40],"13 videos <14 d, max 81k; we did Meta glasses 26 Dec + Muse 18/21 Dec.",
 [N("https://letsdatascience.com/news/meta-rolls-out-muse-beta-on-its-ai-glasses-dbcaa6df","Let's Data Science",7,"medium",""),YT("meta glasses muse beta","13 <14d max 81k")],
 [55,30,40,40,40,5,30,40,0],["-","-","-","-","-"],"-",False,gap="low",dem="81k",comp="13"))
c.append(C("Gemini gets dedicated cryptanalysis safeguards (DeepMind 27 Dec)","emerging","27 Dec",
 [40,60,55,45,50,40,45,45],"Same angle as our 24 Dec 'Claude refusing math' video; low demand ('gemini cryptography' max 21.6k).",
 [N("https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/","Google DeepMind",1,"high",""),N("https://www.unite.ai/google-deepmind-starts-limiting-gemini-help-for-cryptographic-attacks/","Unite AI",1,"medium",""),YT("gemini cryptography","3 <14d max 21.6k")],
 [30,30,30,40,40,5,30,40,0],["-","-","-","-","-"],"-",False,gap="medium",dem="low",comp="-"))
c.append(C("ChatGPT/Codex holiday usage-limit resets (25-26 Dec)","emerging","25-27 Dec",
 [55,45,40,35,40,40,35,20],"Already over by publish time; caps not published.",
 [N("https://buttondown.com/gwt-lab-daily/archive/chatgpt-usage-limits-reset-again-this-weekend/","GWT Lab Daily",2,"low",""),N("https://andro-news.com/en/openai-teases-daily-holiday-resets-for-codex-usage-limits/","Andro News",3,"low",""),YT("chatgpt usage limits reset","2 <14d max 43k")],
 [30,60,50,30,40,5,40,90,0],["-","-","-","-","-"],"-",False,gap="-",dem="-",comp="-"))
c.append(C("Pew/Gallup: Americans' views of AI turned more negative in 2026; young adults' optimism flips to concern","validated","Pew 9 Dec, Mashable 27 Dec",
 [60,50,40,55,62,55,45,40],"Same angle as 24 Dec Bain 'Gen Z refuses AI content' video.",
 [N("https://www.pewresearch.org/internet/2026/12/09/americans-views-of-ai-turned-more-negative-in-2026/","Pew Research",19,"high",""),N("https://fortune.com/2026/12/19/americans-ai-negative-pew-survey-1-trillion-investment/","Fortune",9,"high",""),YT("americans ai negative poll","5 <14d max 46k")],
 [40,20,20,30,30,5,20,40,0],["-","-","-","-","-"],"-",False,gap="-",dem="46k",comp="5"))
c.append(C("AI medical scribes causing surprise bills for patients (Washington Post)","experimental","27 Dec",
 [40,65,45,55,60,55,45,45],"Health billing is US-specific and not what 18-23s use; single report.",
 [N("https://riorundown.substack.com/p/ai-news-dec-27-2026-ai-safety-and","Rio Rundown (Washington Post)",1,"medium","")],
 [30,30,60,40,40,10,30,40,0],["-","-","-","-","-"],"-",False,gap="?",dem="?",comp="-"))
c.append(C("Claude Code outage (27 Dec) may have damaged users' files","emerging","27 Dec",
 [35,60,50,40,40,40,40,35],"Developer tool, not this audience.",
 [N("https://dailyaibrief.com/news/anthropic-claude-code-cowork-outage-files-missing-damaged-nc0exjbu","Daily AI Brief",1,"low","")],
 [30,30,60,30,40,5,30,60,0],["-","-","-","-","-"],"-",False,gap="?",dem="?",comp="-"))
c.append(C("New York RAISE Act takes effect 1 Jan (frontier AI safety disclosures, 72 h incident reports)","experimental","Jan 1",
 [30,68,55,38,35,32,35,70],"Rule for AI companies, changes nothing young people use.",
 [N("https://riorundown.substack.com/p/ai-news-dec-27-2026-ai-safety-and","Rio Rundown (Gothamist)",1,"medium","")],
 [20,30,30,40,40,5,30,40,0],["-","-","-","-","-"],"-",False,gap="?",dem="low",comp="-"))
c.append(C("Spotify AI slop worries (autocomplete 'spotify ai slop', 'spotify ai songs are out of control')","experimental","ongoing",
 [60,40,30,55,58,50,62,30],"Demand signal only from autocomplete; no new Spotify AI news this week found.",
 [AC("spotify ai","'spotify ai slop', 'spotify ai songs are out of control'"),N("https://techcrunch.com/2026/05/22/spotifys-ai-bet-more-of-everything-less-of-what-you-want/","TechCrunch",220,"high","old")],
 [40,30,60,30,40,20,30,30,0],["-","-","-","-","-"],"-",False,gap="?",dem="autocomplete",comp="-"))
for t,w in [("OpenAI claims full BSD-formula proof","research claim, not for this audience"),("Trump lets AI chip export bill become law","geopolitics"),("Trump Taiwan text","politics"),("Hinton wants FDA-style AI rules","opinion"),
 ("Mistral Vibe sandbox breach","developer security"),("UBTECH 5,000th humanoid","industrial robotics"),("SK Hynix HBM4E","chips/stocks"),("India IT outlook cut","finance/industry"),("Tencent dissolves YouTu lab","corporate"),
 ("Japan Y160T growth plan","policy/finance"),("Frontier Model Forum as safety broker","policy"),("AI credit default swaps record","finance - excluded by audience rule"),("Korea customs AI hack","breach, AI link unverified"),
 ("Paribu $13.58M AI SQL attack","crypto exchange breach"),("50+ Chinese payment firms AI attacks","China B2B security"),("OKX CEO: AI replaced 99% of coding","unverified CEO claim"),("Zoho founder stops coding by hand","founder anecdote"),
 ("Marcus: Anthropic growth slowing","finance/opinion"),("'No Claude' licence in China","developer licensing"),("Tesla FSD v15.2 Grok voice","<1% of Tesla fleet, not 18-23"),("MiniMax M4 designs chip","unmanufactured claim"),
 ("Samsung humanoids before CES","pre-announcement"),("Neutrino-2 compressed model","developer"),("AI-assisted generalized Riemann proof","research"),("Vercel Auto Routing / Kimi K3.2","developer"),("Fender agents.md","niche"),
 ("Chipotle AI prep tool","restaurant ops"),("ChatPlayground / AskAnyModel lifetime deals","ads/affiliate deals, not news"),("RTX 50 laptop holiday deals","deals, not AI news"),("Neural path tracing indie engine","developer curiosity"),
 ("iOS 27 coolest features roundup","roundup, not new"),("Gemini-powered Siri","no new date this week; rumour"),("YouTube AI age estimation","launched 2025, no new change found"),("TikTok AI-content controls (4 Dec)","24 days old, already covered widely"),
 ("Snapchat AI Sponsored Snaps","advertiser product, old"),("Wired 'I'm a widget guy now'","duplicate of Claude widgets"),("Engadget: Claude vs ChatGPT opinion pieces","opinion, no change"),("Science chatbot safe-advice study","used 26 Dec slot 1"),
 ("Dutch Meta glasses ban","used 26 Dec slot 2"),("Steam Next Fest Feb 2027 cancelled","folded into Steam AI candidate"),("Mercor: humans beat GPT-6.2 Astra at captions","novelty study, single source"),
 ("Nature: 128k AI-hallucinated citations","academics, not students' daily tools"),("Superintelligence 1 GSM8K","research"),("Danish oral defence of written work","Aug 2026, old"),("ChatGPT sound generation","used 27 Dec slot 1"),
 ("Paint/Notepad AI subscription","used 27 Dec slot 2"),("Roblox agentic Studio","Apr/Nov 2026, no new change; 'claude ai roblox' autocomplete only"),("Beijing court: can't fire engineer for AI","China labour case")]:
  c.append(S(t,w))
json.dump(c,open('/home/claude/videos-repo/engine/data/cycles/2026-12-28/candidates.json','w'),indent=1,ensure_ascii=False)
print(len(c),sum(1 for x in c if x.get('screened')))
