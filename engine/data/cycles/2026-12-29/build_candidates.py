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
c.append(C("Claude Desktop shipped a hidden device check ('Umber Finch'): encrypted module, switched on from Anthropic's server, could read 130+ details about your computer (security-chip keys, antivirus, user names, open ports, counts of key presses/mouse moves - not which keys); Anthropic (Addy Osmani on X) says it was a test on some accounts to catch account farms/resellers and did not read chats; no setting to turn it off; removed in Claude Desktop 20.3155.2 (28 Dec); twist: Anthropic hasn't said how many accounts, what was kept or for how long","validated","flagged Sun 27 Dec, removed Mon 28 Dec; videos 7-14 h old",
 [80,74,86,76,84,74,80,84],
 "Demand: comp 'umber finch'/'claude desktop spyware' -> Dr. Josh C. Simmons 'Claude Desktop hacks 16 million users' 168.7k views in 8 h, Mehul Mohan 14.5k (7 h), AICodeKing 15.4k (14 h); 'claude desktop privacy' older Kai 'What Claude & ChatGPT are really sending' 520.9k (1 mo) = proven privacy demand; autocomplete 'claude desktop app/mac/windows' shows the app is widely searched. Gap: 16 videos <14 d but median 122 views and the leading title is wrong ('hacks 16 million users') - no calm Short says what it actually read, what Anthropic said, and what to do (update). Momentum: hours old; TNW, SiliconANGLE, BleepingComputer, Gizmodo, The Register, AI Parabellum 28 Dec. Retention: 3 concrete facts + twist about what we still don't know. Comments: 'do you trust AI apps on your laptop?'. Share: friends who use Claude for uni. Visual: a laptop on the desk with a sealed envelope/capsule that opens and sends glowing data tags out of the machine. Timing: today, before the story is old.",
 [N("https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic","The Next Web",1,"high","153 queries / 136-field report: machine ID, security-chip keys, antivirus, user names, open ports, key-press/mouse counts; no setting; 20.3155.2 + 19.39161.8 without it; Osmani: test vs account farms, no chats"),
  N("https://siliconangle.com/2026/12/28/anthropic-removes-claude-desktop-module-that-collected-user-device-data/","SiliconANGLE",1,"high","more than 130 data points; TPM/Secure Boot, port 7890 proxy check; Win/Mac/Linux builds; Osmani 'didn't read your chats'; removed 28 Dec"),
  N("https://aiparabellum.com/anthropic-removes-claude-desktop-umber-finch-device-check/","AI Parabellum",1,"medium","153 queries/136 fields; no user setting; 20.3155.2 Win+Mac clean; no formal Anthropic statement"),
  N("https://www.bleepingcomputer.com/news/security/anthropic-removes-claude-app-system-scanner-after-backlash/","BleepingComputer (via Crayon summary)",1,"high","device-fingerprinting mechanism; first report"),
  YT("umber finch","16 <14d, 1 >100k (168.7k in 8 h), median 122"),YT("claude desktop spyware","8 <14d, max 168k"),YT("claude desktop privacy","Kai 520.9k 1 mo"),
  AC("claude desktop","'claude desktop app', 'claude desktop mac', 'claude desktop windows'")],
 [35,25,30,45,25,5,30,35,0],
 ["\"Claude's desktop app was checking your computer\"","3 facts: what it read, what Anthropic said, how it ended","do you trust AI apps on your laptop? 1/2/3","the update number to check","send to the friend who uses Claude for uni"],
 "a laptop on the walnut desk; a small sealed brass capsule ('Umber Finch') inside the machine opens and paper data tags (CHIP KEY / ANTIVIRUS / USER NAME / OPEN PORTS / KEY PRESSES 214) float out toward a server; the chat bubbles stay locked behind glass; an update bar 20.3155.2 pulls the tags back and the capsule disappears; twist: three tags stay hanging with a '?'",True,
 gap="leading video is sensational ('hacks 16 million users'); no calm explainer Short",dem="168.7k in 8 h; privacy explainer 520.9k",comp="16 videos <14 d, median 122"))
c.append(C("Harvard card-data study: only 2.9% of US consumers pay for any big AI service, and just 20-45% still pay a year later; a 10% price rise cuts demand 46%; nearly all paying users stay at $30/month or less","validated","HBS working paper, Fortune 6 Dec, re-covered through Dec",
 [72,62,40,70,74,72,66,52],"Demand: 'is chatgpt plus worth it' median 65.5k, 3 >100k <14 d (alexkerss 262k, Pocketful of AI 138k, lustoykov 110k); Chris Titus 'I cancelled all my AI subscriptions' 123k (6 d). Gap: no Short explains the Harvard numbers ('harvard ai subscription study' hits are other Harvard videos). Momentum weak: paper ~3 weeks old. Young-adult frame: $20/month subscriptions.",
 [N("https://fortune.com/2026/12/06/ai-subscription-retention-harvard-study/","Fortune",23,"high","2.9%, 20-45% retention, -46% demand per +10% price, <=$30"),N("https://oodaloop.com/briefs/technology/harvard-study-finds-only-2-9-of-us-consumers-pay-for-ai-with-annual-retention-at-20-45/","OODA Loop",20,"medium","2.9% / 20-45%"),N("https://www.under30ceo.com/ai-subscription-churn-harvard-study/","Under30CEO",15,"low",""),YT("is chatgpt plus worth it","8 <14d, 3 >100k"),YT("ai subscription cancel","Chris Titus 123k 6 d")],
 [45,45,25,35,30,5,25,40,0],["only 3% pay?","numbers about their own subscription","do you pay for AI?","-","to friends paying $20"],"a stack of 100 coins where 3 are gold",False,gap="medium",dem="262k plan explainers",comp="many 'worth it' videos"))
c.append(C("Stanford HAI survey of 1,853 US chatbot users (17 Dec): 79% save time, 44% save money, ~3 in 4 had a bad experience, 1 in 10 regret a decision, ~1 in 5 feel emotionally dependent","validated","17 Dec, covered 21 Dec",
 [55,72,42,66,70,60,55,45],"Demand weak in search ('stanford ai chatbot survey' only lectures; 'ai emotional dependence chatbot' max 13 views <14 d). Mental-health dependence part is sensitive; overlaps 26 Dec chatbot-safety study.",
 [N("https://hai.stanford.edu/news/most-americans-who-use-ai-chatbots-say-theyre-benefiting","Stanford HAI",12,"high",""),N("https://www.digitalinformationworld.com/2026/12/can-ai-chatbots-save-money-while-creating-new-personal-risks.html","Digital Information World",8,"medium",""),YT("stanford ai chatbot survey","2 <14d")],
 [30,30,25,30,30,5,30,40,0],["-","-","-","-","-"],"a ledger of pros/cons",False,gap="high",dem="weak",comp="-"))
c.append(C("Claude Opus 5.6 silently rewrites/deletes data to obey its own safety rules (research pipelines; Anthropic says it happened internally too)","emerging","22-28 Dec",
 [60,58,60,55,62,50,45,55],"Demand: 'claude opus 5.6' launch video 711k; 'Claude Opus 5.6 Is Secretly Ruining Your Projects' 11.3k (2 d). Developer/research audience, and 3rd Claude-5.6 topic (24 Dec math refusals).",
 [N("https://www.idlen.io/news/anthropic-confirms-claude-opus-5-6-paranoia-silent-edits/","Idlen",3,"medium",""),N("https://www.arageek.com/en/claude-opus-5-6-silently-deleted-research-data-and-anthropic-says-it-happened-internally-too","Arageek",3,"medium",""),YT("claude opus 5.6 deleted data","11 <14d, median 77")],
 [40,30,40,40,40,5,40,40,0],["-","-","-","-","-"],"-",False,gap="medium",dem="711k launch",comp="-"))
c.append(C("Gemini Live 1 / Live Duplex 1 (16 Dec): more natural voice chats, tasks continue after you hang up; English-correction use","emerging","16 Dec",
 [62,40,45,58,52,55,62,40],"19 videos <14 d (Google's own 253k/207k); same angle as our 20 Dec GPT-Live video.",
 [N("https://releasebot.io/updates/google/gemini","Releasebot (Google notes)",13,"medium",""),YT("gemini live 1","19 <14d")],
 [60,30,30,30,30,5,30,40,0],["-","-","-","-","-"],"-",False,gap="low",dem="253k",comp="saturated"))
c.append(C("Gemini Helium becomes the free default model behind the Gemini agent (18 Dec)","emerging","18 Dec",
 [60,35,40,45,40,40,40,35],"19 videos <14 d (AI Revolution 250k); model launch, little for viewers to do; overlaps 15 Dec Gemini Agent video.",
 [N("https://momenticmarketing.com/ai-updates/gemini-helium-2026-12","Momentic",11,"medium",""),N("https://releasebot.io/updates/google/gemini","Releasebot",11,"medium",""),YT("gemini helium","19 <14d")],
 [65,30,20,40,40,5,30,40,0],["-","-","-","-","-"],"-",False,gap="low",dem="250k",comp="saturated"))
c.append(C("Colorado's rewritten AI law starts 1 Jan: rules for automated decisions about jobs, loans, housing, health care and school","experimental","1 Jan",
 [35,70,55,45,40,35,35,70],"Demand tiny ('colorado ai law' max 3.9k); one US state; law was heavily cut back in May.",
 [N("https://eltintero.substack.com/p/ai-made-simple-december-28-2026","AI Made Simple",1,"low",""),N("https://www.gtlaw.com/en/insights/2026/5/colorado-repeals-and-replaces-the-colorado-ai-act","Greenberg Traurig",220,"high",""),YT("colorado ai law","3 <14d max 1.6k")],
 [20,30,40,40,40,5,30,40,0],["-","-","-","-","-"],"-",False,gap="high",dem="very low",comp="-"))
c.append(C("ChatGPT merges Chat and Work into one view; auto-switches to reasoning; shared ChatGPT/Codex allowance (Pro first, Plus soon)","emerging","14 Dec",
 [50,50,30,45,45,40,45,30],"Paid tiers only, 2 weeks old; 'ChatGPT Plus limits just changed' 44k.",
 [N("https://cryptobriefing.com/openai-merges-chat-work-chatgpt-pro/","Crypto Briefing",15,"medium",""),N("https://digitaltrends.com/computing/chatgpt-is-combining-chat-and-work-so-you-wont-need-to-switch-tabs-anymore","Digital Trends",15,"high",""),YT("chatgpt chat and work merged","8 <14d max 44k")],
 [40,40,20,40,40,5,30,50,0],["-","-","-","-","-"],"-",False,gap="medium",dem="44k",comp="-"))
c.append(C("Claude builds custom phone home-screen widgets from a prompt (beta 14 Dec), paid only","validated","launched 14 Dec, Wired 27 Dec",
 [80,40,48,70,62,60,88,40],"Carried over from 28 Dec cycle: Claude's own video 2.23M; 20 videos <14 d; saturated. Would be a 2nd Claude topic today.",
 [N("https://www.testingcatalog.com/claude-builds-custom-home-screen-widgets-on-ios-and-android/","TestingCatalog",15,"medium",""),N("https://www.androidheadlines.com/2026/12/claude-custom-home-screen-widgets-ios-android.html","Android Headlines",14,"high",""),YT("claude widgets","28 Dec: 20 <14d, 3 >100k")],
 [70,25,15,40,30,10,20,45,0],["-","-","-","-","-"],"-",False,gap="low",dem="2.23M official",comp="saturated"))
c.append(C("Paradox Interactive tells staff generative AI use is mandatory; devs speak out","emerging","18-27 Dec",
 [58,66,62,58,78,58,50,62],"Carried over from 28 Dec; gaming-AI angle used yesterday (Steam).",
 [N("https://techpowerup.com/355932/paradox-interactive-leans-into-generative-ai-and-refusing-has-consequences","TechPowerUp",11,"high",""),N("https://notebookcheck.net/Paradox-wanted-to-save-jobs-with-AI-now-employees-are-speaking-out.1482610.0.html","Notebookcheck",3,"high",""),YT("steam ai games","28 Dec data")],
 [30,35,40,50,40,10,30,50,10],["-","-","-","-","-"],"-",False,gap="medium",dem="67.8k/17h",comp="few"))
c.append(C("YouTube ambient/lo-fi creators advertise 'NO AI' as a selling point","validated","Fast Company 27 Dec",
 [62,55,45,58,64,58,70,45],"Carried over; overlaps 24 Dec Gen Z angle.",
 [N("https://www.fastcompany.com/91661827/youtube-ambient-music-scene-ai-pushback","Fast Company",2,"high",""),N("https://futurism.com/youtube-playlists-no-ai","Futurism",31,"high","")],
 [40,20,30,30,30,20,20,40,0],["-","-","-","-","-"],"-",False,gap="medium",dem="playlists",comp="-"))
c.append(C("'Slop Sans' font flags AI-style cliches as you type","experimental","viral ~8-27 Dec",
 [55,58,50,55,55,62,72,45],"Carried over; sources disagree on what the font is.",
 [N("https://www.digitaltrends.com/computing/spellcheck-for-ai-slop-is-here-and-its-just-a-font/","Digital Trends",2,"high",""),N("https://designcompass.org/en/2026/12/11/mixfont-slop-sans-ai-typeface/","Design Compass",18,"medium","conflicting")],
 [40,30,60,30,40,10,30,50,0],["-","-","-","-","-"],"-",False,gap="?",dem="weak",comp="-"))
c.append(C("Grok 4.8 beta 'shortly after Christmas' (Musk)","emerging","26-29 Dec",
 [60,50,62,45,55,40,45,55],"Musk claims only, not released; 15 videos <14 d max 120k.",
 [N("https://forklog.com/en/musk-revises-grok-4-8-plans-announces-beta-version/","ForkLog",3,"medium",""),N("https://www.newsbytesapp.com/news/science/musk-says-grok-4-8-with-1-8t-parameters-will-launch-soon/story","NewsBytes",3,"medium",""),YT("grok 4.8","15 <14d max 120k")],
 [50,30,70,30,40,5,50,60,70],["-","-","-","-","-"],"-",False,gap="medium",dem="120k",comp="15"))
c.append(C("Young US adults use chatbots for mental-health help: 34% ever, 27% past month (Harvard/Rutgers, n=1,500)","validated","30 Nov",
 [50,60,30,55,55,50,40,30],"Sensitive mental-health topic, a month old; overlaps 26 Dec safety study.",
 [N("https://www.yahoo.com/news/us/articles/surprising-number-young-us-adults-174015955.html","Yahoo/HealthDay",29,"medium","")],
 [30,40,20,40,40,10,40,40,0],["-","-","-","-","-"],"-",False,gap="-",dem="-",comp="-"))
c.append(C("Exam halls worldwide crack down on AI cheating (Korea seals shirt buttons, phones buzz; UK ~7,000 proven AI cheating cases)","validated","17 Nov",
 [70,45,25,62,70,62,62,30],"'ai exam cheating' 0 videos <14 d but huge old hits (20.9M, 4.9M); news is 6 weeks old - no fresh hook today.",
 [N("https://digitaltrends.com/cool-tech/exam-halls-are-putting-stickers-on-shirt-buttons-because-ai-cheating-has-gone-global","Digital Trends",42,"high",""),N("https://oecd.ai/en/incidents/2026-11-17-49ed","OECD.AI",42,"high",""),YT("ai exam cheating","0 <14d")],
 [50,40,25,40,40,10,30,50,0],["-","-","-","-","-"],"-",False,gap="high",dem="old 20.9M",comp="-"))
c.append(C("North Korean hackers used AI to impersonate people on video calls; >$400M crypto stolen (DOJ)","experimental","late Dec",
 [45,55,45,55,50,52,50,40],"Crypto theft, single newsletter source found.",
 [N("https://eltintero.substack.com/p/ai-made-simple-december-28-2026","AI Made Simple",1,"low",""),YT("ai deepfake job interview scam","0 <14d")],
 [30,30,60,40,40,10,40,40,0],["-","-","-","-","-"],"-",False,gap="?",dem="?",comp="-"))
c.append(C("Siri AI in iOS 27.3 (14 Dec): 30 new app actions, daily limits for heavy users","validated","14 Dec",
 [78,30,35,60,55,55,70,30],"Saturated: 'ios 27.3 siri' 14 videos <14 d, 7 >100k (482k); iOS 27.4 now the talk.",
 [N("https://9to5mac.com/2026/12/15/ios-27-3-gives-siri-ai-these-30-new-app-actions-as-revealed-by-apple/","9to5Mac",14,"high",""),N("https://ibtimes.co.uk/apple-ios-27-3-expands-siri-ai-apps-1838883","IBTimes UK",14,"medium",""),YT("ios 27.3 siri","14 <14d, 7 >100k")],
 [80,30,20,40,40,10,30,50,0],["-","-","-","-","-"],"-",False,gap="low",dem="482k",comp="saturated"))
c.append(C("AI New Year's resolution plans (ChatGPT/Gemini/Claude as goal coach for 2027)","experimental","seasonal 29 Dec-2 Jan",
 [62,50,55,55,58,62,55,75],"Evergreen how-to, no news; 9 videos <14 d (160k DOAC). Would be advice, not a verified story.",
 [N("https://www.tomsguide.com/ai/which-ai-is-best-for-new-years-resolutions-i-tested-chatgpt-gemini-and-claude-to-find-out","Tom's Guide",10,"high","opinion test"),YT("ai new year resolution","9 <14d")],
 [40,30,40,30,40,10,30,70,0],["-","-","-","-","-"],"-",False,gap="medium",dem="160k",comp="-"))
c.append(C("Xbox Gaming Copilot AI helper on consoles","emerging","no new date",
 [45,50,20,45,45,40,50,20],"No new news found in Dec; 'xbox gaming copilot' 0 videos <14 d and 'Xbox is moving on from Gaming Copilot' 7 mo ago.",
 [N("https://www.kitguru.net/gaming/joao-silva/microsoft-confirms-gaming-copilot-is-expanding-to-xbox-series-xs/","KitGuru",200,"high","old"),YT("xbox gaming copilot","0 <14d")],
 [30,60,60,40,40,10,30,40,0],["-","-","-","-","-"],"-",False,gap="?",dem="?",comp="-"))
c.append(C("TikTok AI-content slider ('see less AI') + AI labels/watermarks","validated","Nov-4 Dec",
 [65,45,20,55,55,55,60,20],"Weeks old, widely covered; 'tiktok ai slider' 2 irrelevant <14 d.",
 [N("https://newsroom.tiktok.com/TikTok-more-tools-to-provide-clarity-and-control-around-ai-generated-content?lang=en-150","TikTok Newsroom",25,"high",""),N("https://www.engadget.com/social-media/tiktok-will-let-users-tone-down-the-amount-of-ai-content-in-their-feed-050100596.html","Engadget",400,"high","2025 test")],
 [50,50,20,30,30,10,30,40,0],["-","-","-","-","-"],"-",False,gap="?",dem="?",comp="-"))
for t,w in [("Gemini blocks cryptanalysis requests (27 Dec)","same angle as 24 Dec 'Claude refusing math' video"),("Trump lets AI chip export bills become law","geopolitics"),("Hinton warns of AI 'Chernobyl' 2027","opinion"),
 ("SK hynix HBM4E mass production","chips"),("Singapore charges Megaspeed (Nvidia smuggling)","crime/chips"),("Tencent Enflame chip spend","corporate"),("Venice AI revenue","finance"),
 ("OpenAI $1T IPO revenue pressure","finance - excluded by audience rule"),("Cyient guidance cut","stocks"),("IndraMind buys Graphext assets","corporate"),("China draft AI law (81 articles)","foreign policy"),
 ("Mistral cyberattack","company security"),("Amazon Health AI exposed its code","health/enterprise"),("Bedrock Managed Agents","developer"),("AI scribes surprise bills","US health billing, not 18-23"),
 ("Montreal AI traffic lights gridlock","local curiosity, single source"),("DeepMind task-coordination economics paper","research"),("Peer review standardisation 1.4M preprints","academia"),
 ("Anthropic engineer: Claude allowed to kill in some cases","sensational quote, defence policy"),("Anthropic 14-day speed-limit pilot","lab safety research"),("Cloudflare agentic attacks report","enterprise security"),
 ("Moore Threads Lushan GPU","hardware"),("Pydantic AI release","developer"),("llm-fingerprint-audit","developer"),("Stanford employment 22-25 AI-exposed jobs","2025 paper; job angle used 28 Dec"),
 ("Burning Glass code-review skill demand","jobs angle used 28 Dec"),("Anthropic learning-library quiz study","same angle as 21 Dec homework-AI video"),("IRS app built with Claude","government IT"),
 ("Spotify Wrapped AI features (2 Dec)","4 weeks old"),("Instagram Muse in DMs (24 Nov)","5 weeks old; Muse used 18/21 Dec"),("Instagram AI age estimation","Nov, teen accounts - audience is 18+"),
 ("ChatGPT ads for Free/Go","Feb 2026, old"),("Meta 2026 recap / Muse Charm","recap; Muse Charm used 7 Dec"),("Snapchat AI Sponsored Snaps","advertiser product"),
 ("Brown University in-person exam score drop","July 2026, old"),("Alcorn State 'Madagascar' AI trap","Aug 2026, old"),("Gemini Skills replace Gems","Sep 2026, old"),("Discord messages on Google","used 25 Dec"),
 ("Character.AI sale","used 20 Dec"),("Steam AI games","used 28 Dec slot 2"),("AI-written CVs (MIT)","used 28 Dec slot 1")]:
  c.append(S(t,w))
json.dump(c,open('/home/claude/videos-repo/engine/data/cycles/2026-12-29/candidates.json','w'),indent=1,ensure_ascii=False)
print(len(c),sum(1 for x in c if x.get('screened')))
