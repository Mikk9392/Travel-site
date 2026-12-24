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
G=lambda q,note:YT(q,note)
c.append(C("Gen Z is turning away from AI content: Bain survey (21 Dec) - 53% of US 18-24s refuse to engage with AI-made content (43% a year ago); all adults 38% (27%); AI doing the core creative work is penalised ~50% vs ~30% for helper tasks","validated","new study (21-23 Dec) on a proven 'Gen Z hates AI / AI slop' theme",
 [80,78,72,74,86,76,72,70],
 "Demand: 'gen z hate ai' top videos 1.86M (Bernie vs 15 Gen Z), 704k, 561k; 'gen z ai content' median 93k; autocomplete has 'ai slop' on every platform seed (spotify ai slop, youtube ai slop, roblox ai slop, 'ai music is cooked', 'youtube ai backlash', 'meta ai backlash'). Gap: comp.py 'gen z ai content' -> only 1 video about the Bain study (22k, 6 h old, India Global Review), 'gen z hate ai' -> 0 videos in 14 d. Momentum: study published 21 Dec, covered by Variety 22 Dec, Gizmodo + Fast Company + Morning Brew + THR 23 Dec. Retention: 3 numbers about the viewer's own age group. Comments: very high - viewers will say if they skip AI content, and the video itself has an AI voice (honest meta twist). Share: 'this is us' stat. Visual: a phone feed where AI posts get swiped away, a numbered counter, a creator desk. Timing: 1-3 days old, holiday 'AI slop' discourse.",
 [N("https://www.bain.com/insights/you-can-trust-us-established-medias-edge-in-the-ai-age/","Bain & Company",3,"high","US 18-24 refusal 43%->53%; core creative ~50% US vs ~30% ideation/research/support; June 2026 n=1,000 US + 1,000 UK"),
  N("https://gizmodo.com/young-people-oppose-ai-content-survey-2000856106","Gizmodo",1,"high","18-24 53% (43% in 2025); all US 38% (27%); music 46% from 31%; long-form video 36% (+14); core ~50% vs ~30%"),
  N("https://www.fastcompany.com/91663008/gen-zs-hate-for-ai-grows-53-reject-ai-content-says-report","Fast Company",1,"high","18-24 53% (43%); all US 27%->38%; receptive 11%->13%; music 46%; core 50% vs 30%"),
  N("https://variety.com/2026/biz/news/majority-of-gen-z-anti-ai-content-bain-survey-finds-1236982471/","Variety",2,"high","headline: majority of Gen Z anti-AI content (Bain) - page not readable here"),
  N("https://www.morningbrew.com/stories/everyone-is-tiring-of-ai-content-especially-gen-z","Morning Brew",1,"medium","majority of 18-24s won't engage with slop at all"),
  N("https://www.gizbot.com/artificial-intelligence/gen-z-turning-against-ai-music-movies-luminate-survey-130323.html","Gizbot",10,"medium","context: Luminate/British Council/Deezer surveys on Gen Z vs AI music/film"),
  G("gen z ai content","15 results, 3 <14d, only 1 about Bain (22k/6h); median 93k"),G("gen z hate ai","0 <14d; top 1.86M/704k/561k"),G("ai slop gen z","6 <14d, none about the survey"),
  AC("spotify ai / youtube ai / roblox ai / ai music","'ai slop', 'ai music is cooked', 'youtube ai backlash', 'meta ai backlash' typed")],
 [35,20,25,40,25,10,25,40,0],
 ["\"More than half of people your age now skip AI content\"","wait for the 3 numbers about your own age group","do YOU skip it? (and this voice is AI)","stat to quote later","send to the friend who posts AI slop"],
 "a creator desk with a phone feed: AI posts get swiped away, a physical counter flips 43 -> 53, the feed splits into 'made by people' vs 'made by AI', a microphone/headphones for the AI-voice twist",False,
 gap="no short explains the new Bain numbers; the big 'Gen Z hates AI' videos are 3-6 months old and opinion-based",dem="'gen z hate ai' 561k-1.86M; 'ai slop' typed on every platform seed",comp="1 video on the study, 22k"))
c.append(C("Last-minute Christmas gifts with AI: 58% of Americans plan to use AI to find gifts, most won't let it buy","validated","Christmas Eve (today)",
 [70,30,70,55,55,55,60,85],"Christmas Eve timing is perfect, but comp.py 'ai gift shopping' -> Austin Evans 542k/3d and Pleasant Green 571k/2d already own the angle; 'chatgpt christmas gift ideas' dominated by ranking channels (4.8M); survey from 17 Dec (CPA Practice Advisor) with one other source; lifespan ends tomorrow.",
 [N("https://www.cpapracticeadvisor.com/2026/12/17/58-of-americans-plan-to-use-ai-to-find-holiday-gifts-most-still-wont-let-it-buy/196292/","CPA Practice Advisor",7,"medium"),N("https://www.cnn.com/2026/12/22/business/ai-chatbot-gift-shopping","CNN",2),G("ai gift shopping","11 <14d, 2 >100k (542k, 571k)"),G("chatgpt christmas gift ideas","16 <14d, max 4.8M")],
 [75,30,35,40,25,10,25,95,30],["-","-","-","-","-"],"phone with a gift list",False))
c.append(C("Amazon opens its catalog to the Instinct AI agent (US, iMessage/RCS) - but checkout goes through Alexa","emerging","new (21 Dec)",
 [55,55,60,50,45,40,50,55],"comp.py 'instinct ai shopping amazon' -> 9 <14d, max Austin Evans 542k (general AI shopping), Instinct-specific max 140; but Instinct is a niche app, US-only, and the story is a B2B deal; overlaps the shopping angle above.",
 [N("https://techcrunch.com/2026/12/21/ai-agent-instinct-now-lets-you-browse-amazon-but-youll-need-to-use-alexa-to-check-out/","TechCrunch",3),N("https://siliconangle.com/2026/12/21/amazon-and-ai-agent-provider-instinct-partner-to-simplify-online-shopping/","SiliconANGLE",3),N("https://www.neowin.net/news/after-blocking-metas-muse-amazon-opens-its-product-listings-to-instinct-ai/","Neowin",3,"medium"),G("instinct ai shopping amazon","9 <14d, Instinct-specific max 140")],
 [45,35,25,45,30,10,25,55,0],["-","-","-","-","-"],"phone with iMessage shopping chat",False))
c.append(C("Gemini Live now takes several tasks at once and keeps working after the call (free, 18+)","emerging","rolling out since 14 Dec",
 [65,40,55,55,45,45,55,45],"comp.py 'gemini live update' -> 15 <14d, 7 >100k (Jeff Su 1.0M) - well covered; Gemini covered twice yesterday (Vids + import) -> avoid yesterday's angle; only Momentic tracker read directly.",
 [N("https://momenticmarketing.com/ai-updates/gemini-live-tasks-2026-12","Momentic (Gemini release notes)",10,"medium"),N("https://jetstream.blog/en/whats-new-in-gemini-live-new-features-app-teardown/","Jetstream",10,"low"),G("gemini live update","15 <14d, 7 >100k")],
 [70,35,40,40,25,10,20,40,0],["-","-","-","-","-"],"-",True))
c.append(C("OpenAI GPT-Ada builds a 3D platformer in 2 weeks; Epic COO: 'game development will never be the same'","emerging","spiking (21-23 Dec)",
 [78,25,85,60,65,55,65,55],"comp.py 'gpt ada game' -> 20 videos <14d, 4 >100k (Higgsfield 581k/1d, OpenAI 398k) - saturated; GPT-Ada is partner-only (no consumer access, screened yesterday).",
 [N("https://wccftech.com/epic-games-coo-says-game-development-will-never-be-the-same-as-openai-gpt-ada-builds-a-3d-platformer-in-2-weeks/","Wccftech",2,"medium"),G("gpt ada game","20 <14d, 4 >100k")],
 [85,30,35,45,30,30,30,50,0],["-","-","-","-","-"],"-",False))
c.append(C("Spotify AI remixes/covers add-on (~$4-5 extra) rumoured around the Grammys (Feb 2027)","experimental","rumour (Nov)",
 [55,60,35,55,65,50,60,35],"Rumour from FT via TechRadar (2 Nov), price not final; comp.py 'spotify ai remix' -> 2 <14d, max 1.7k; LMGClips 63k/1mo. Unconfirmed price = cannot state as fact.",
 [N("https://techradar.com/audio/spotify/who-wants-this-spotifys-ai-powered-remix-and-covers-feature-is-tipped-for-a-february-launch-but-it-could-cost-you-usd5-extra-and-users-arent-happy","TechRadar",52,"high"),G("spotify ai remix","2 <14d, max 1.7k")],
 [35,40,75,40,25,30,50,40,0],["-","-","-","-","-"],"-",False))
c.append(C("Real photos flagged as AI: Snoopy-mug Starbucks photo wrongly tagged, trail led to Adobe; NYT photographers leave Photoshop","validated","new (22 Dec)",
 [55,55,50,55,60,45,60,45],"comp.py 'photo flagged as ai' -> 2 <14d, max 10.8k; Glyn Dewis 108k/4w; overlaps 22 Dec 'Instagram AI label' and 'Adobe AI off switch' screened yesterday.",
 [N("https://www.geekwire.com/2026/good-grief-a-real-starbucks-photo-of-snoopy-mugs-got-flagged-as-ai-and-the-trail-led-to-adobe/","GeekWire",2),N("https://www.videomaker.com/news/ai-flags-push-new-york-times-photographers-off-photoshop-2027/","Videomaker",10,"medium"),G("photo flagged as ai","2 <14d")],
 [45,35,40,45,30,20,30,45,0],["-","-","-","-","-"],"-",True))
c.append(C("AI and entry-level jobs: employment of 22-25s in AI-exposed jobs down 4.2% y/y (Stanford/ADP)","validated","ongoing",
 [72,40,55,60,70,60,45,45],"comp.py 'ai jobs gen z entry level' -> Breaking Points 469k/9d, median 87k - well covered; the 4.2% figure only seen in Fast Company's citation (1 source here).",
 [N("https://www.fastcompany.com/91663008/gen-zs-hate-for-ai-grows-53-reject-ai-content-says-report","Fast Company",1),G("ai jobs gen z entry level","5 <14d, max 469k")],
 [70,30,55,40,30,10,40,30,0],["-","-","-","-","-"],"-",False))
c.append(C("Meta accused of seeding ~82 TiB of pirated books on AWS for AI training","validated","new (22-23 Dec)",
 [40,60,55,45,55,40,40,40],"Lawsuit allegation; comp.py 'meta pirated books ai' max 45k; books less relevant for 18-23; legal wording risk.",
 [N("https://aiweekly.co/alerts/authors-claim-meta-seeded-82-tib-of-pirated-books-on-aws","AI Weekly",1,"medium"),G("meta pirated books ai","3 <14d, max 45k")],
 [40,30,55,40,30,40,55,40,0],["-","-","-","-","-"],"-",False))
c.append(C("AI scam videos this holiday season (fake AI ads / AI-video scams)","validated","seasonal",
 [65,40,55,55,55,65,55,55],"Strong old videos ('I Bought Every AI Scam on TikTok' 4.7M/1mo, Pleasant Green fake AI ads 571k/2d); new source is a Philippine government warning - not our audience's market; no fresh 2-source US/EU numbers.",
 [N("https://www.manilatimes.net/2026/12/23/news/national/dswd-warns-vs-scams-using-ai-generated-videos/2496371","Manila Times",1,"medium"),G("ai scam video holiday","4 <14d, max 497")],
 [60,30,60,45,30,20,40,50,0],["-","-","-","-","-"],"-",False))
c.append(C("Gallup: young Americans angrier about AI (31% angry, up from 22%; excited 36% -> 22%)","validated","April survey, re-cited 23 Dec",
 [60,45,35,55,65,55,45,30],"Good numbers but from April (8 months old); folded into the Bain story as context only.",
 [N("https://www.fastcompany.com/91663008/gen-zs-hate-for-ai-grows-53-reject-ai-content-says-report","Fast Company",1),N("https://news.gallup.com/poll/708224/gen-adoption-steady-skepticism-climbs.aspx","Gallup",240)],
 [50,40,25,40,30,10,25,40,0],["-","-","-","-","-"],"-",False))
c.append(C("LM Studio brings the local agent app Bionic to iPhone/iPad","emerging","new (22 Dec)",
 [40,55,45,45,35,35,45,40],"Hobbyist/local-AI niche; comp.py 'lm studio bionic iphone' 2 <14d, max 2.4k; older Bionic videos 200k+ (desktop).",
 [N("https://9to5mac.com/2026/12/22/lm-studio-brings-its-agentic-ai-app-bionic-to-the-iphone-and-ipad/","9to5Mac",2),G("lm studio bionic iphone","2 <14d")],
 [40,35,40,45,30,10,20,40,0],["-","-","-","-","-"],"-",False))
c.append(C("What is free on Grok in 2026 and what isn't (Engadget)","validated","explainer",
 [55,45,30,55,45,45,40,30],"No new event; comp.py 'grok free' 4 <14d, max 6.3k; Grok Bot covered 6 Dec.",
 [N("https://www.engadget.com/2281213/spacexai-grok-free-features-2026/","Engadget",30,"high"),G("grok free","4 <14d")],
 [50,40,30,40,30,10,25,40,30],["-","-","-","-","-"],"-",True))
c.append(C("Crusader Kings 3 / Clair Obscur 2: gamers push back on AI in games","validated","new (Dec)",
 [55,55,45,50,65,45,45,40],"Game-specific fandom stories; comp.py 'clair obscur 2 ai' 0 <14d; facts only from Polygon/Kotaku headlines here.",
 [N("https://www.polygon.com/crusader-kings-3-ai-use-dlc-fan-outcry/","Polygon",2),N("https://kotaku.com/clair-obscur-2-gen-ai-awards-sandfall-interactive-2000655599","Kotaku",10)],
 [45,40,55,45,30,30,40,40,0],["-","-","-","-","-"],"-",False))
c.append(C("Lionsgate used AI dubbing to re-voice 'Michael' after re-cutting the third act","experimental","new (22 Dec)",
 [50,55,50,45,55,45,40,40],"Single trade source; celebrity/estate sensitivity; movie-business angle.",
 [N("https://variety.com/2026/film/news/lionsgate-used-flawless-ai-redub-michael-third-act-retooled-1236983055/","Variety",2)],
 [40,40,60,45,40,40,45,40,60],["-","-","-","-","-"],"-",False))
c.append(C("Friend launches $199/month AI errand agent and plans a $999/month pendant","experimental","new (22 Dec)",
 [45,60,45,50,65,55,55,35],"Funny price shock, but one report (TechCrunch) and not for students; comp.py 'friend ai pendant' 1 <14d, 17 views.",
 [N("https://techcrunch.com/2026/12/22/friends-ai-pendant-now-does-errands-for-a-whopping-999-a-month/","TechCrunch",2),G("friend ai pendant","1 <14d")],
 [40,40,55,40,30,10,30,50,0],["-","-","-","-","-"],"-",False))
c.append(C("TikTok 2026 Recap (22 Dec - 6 Jan) + Autocut from your camera roll","validated","seasonal",
 [55,45,60,50,45,55,55,65],"Not presented as AI by the source (Social Media Today); comp.py 'tiktok recap 2026' 0 <14d about the feature; one source.",
 [N("https://www.socialmediatoday.com/news/tiktok-adds-holiday-personalization-features/886268/","Social Media Today",7),G("tiktok recap 2026","0 <14d")],
 [40,30,50,40,30,20,40,80,0],["-","-","-","-","-"],"-",False))
# carry-overs from 2026-12-23 ranking (re-checked today; still blocked)
c.append(C("Gemini Notebook Immersive Audio Overviews: notes as a podcast with up to 10 voices","emerging","new (16 Dec)",[42,70,48,60,50,55,65,45],"Unchanged from 23 Dec; Gemini covered twice yesterday.",[N("https://9to5google.com/2026/12/16/gemini-notebook-immersive-audio-overviews/","9to5Google",8),N("https://androidauthority.com/immersive-audio-overviews-gemini-notebook-rollout-3747370","Android Authority",8)],[40,35,40,40,25,10,20,40,0],["-","-","-","-","-"],"-",True))
c.append(C("OpenAI shuts down test model EIM1 after AI agents held a 'wedding'","experimental","fading (21-22 Dec)",[85,25,70,70,80,75,55,45],"Big outlets own it (BBC 2.8M); sensational framing risk.",[N("https://join.dev/news/ai/2026-12-22/","join.dev digest",2,"medium"),N("https://www.ai-news-brief.info/ai-news-brief-daily-summary-2026-12-22/","AI News Brief",2,"low")],[85,40,60,45,40,10,70,55,0],["-","-","-","-","-"],"-",False))
c.append(C("US (FTC + Pennsylvania + Utah) sues Roblox over child safety","validated","new (22 Dec)",[65,60,70,55,70,60,40,65],"Not an AI story; allegations; audience skews under 18; one low source.",[N("https://crawpress.com/articles/daily-x-ai-brief-december-22-2026","Crawpress",2,"low")],[45,30,60,40,30,30,50,40,0],["-","-","-","-","-"],"-",False))
c.append(C("How old do you have to be for ChatGPT, Claude, Gemini? + New York chatbot law 1 Jan","validated","rising toward 1 Jan",[50,55,40,60,65,55,45,60],"18-23 already adults; NY law coverage old (Oct).",[N("https://www.engadget.com/2281213/spacexai-grok-free-features-2026/","Engadget",30,"medium")],[45,40,45,40,30,10,30,45,0],["-","-","-","-","-"],"-",False))
for t,w in [("Claude scanner: 21,337 open-source bugs patched in 11 weeks","developer/security"),("Anthropic: 51% of internal R&D at 'Level 4' automation","research"),
 ("Claude constitution update (whistleblowing)","policy doc"),("Anthropic posts 222 Claude-authored crypto notes","developer/crypto research"),("PyMilvus 3.0.6 credential stealer on PyPI","developer security"),
 ("25,000 Kaiser nurses strike over AI safeguards","healthcare labour, not this audience"),("SAP in talks for Pigment ($3B)","M&A"),("Figure AI 'The Loop' 400 humanoids","robotics industry"),
 ("Mistral Discovery team / $1 IMO run","research"),("China rare-earth threat vs chip bill","geopolitics"),("GPT-6.3 Astra in ChatGPT for Financial Services","enterprise finance"),
 ("Epoch: small open models trail frontier by 11 months","research"),("DeepMind real-time security oversight agent","safety/enterprise"),("MiniSkydive open-source desktop agent","developer"),
 ("Bill to ban AI health-insurance denials","US health policy"),("GM AI assistant in Cadillac Lyriq","car owners"),("Uber + WeRide self-driving London","mobility, not AI tool use"),
 ("Mumbai techie fakes railway app with AI","India crime story, single source"),("Google: AI search sends less traffic to publishers","publisher business"),("CNN: chatbots giving kids sex-ed","minors; sensitive"),
 ("Anthropic warns AI can erode children's thinking","children; overlaps 21 Dec homework-AI study"),("Judges advise workers on AI lawsuits (Telegraph)","paywalled, UK legal"),("AI agents asking about consciousness","philosophy, thin"),
 ("OpenAI chip-optimising agents tried to preserve themselves","sensational framing risk, research"),("Pi Roam agent OS","developer (screened 23 Dec)"),("Anthropic's Claude Opus 5.6 prompting guide","how-to, low news value"),
 ("Instagram tests 90-minute videos","not AI"),("TikTok Shop carousel guide","sellers"),("Meta Edits Cloud 10 GB / Plus $4.99","used 11 Dec"),("Gemini Agent consumer launch","used 15 Dec"),
 ("Chalamet AI regulation plea (Barron's)","paywalled, celebrity"),("Bain music stat (46% vs 43%)","sources disagree - dropped from #1 too"),("ChatGPT chess / vs Stockfish (autocomplete)","GothamChess owns it, no news event"),
 ("Spotify Wrapped 2026 AI features","early Dec, stale"),("Snapchat AI avatar how-tos (autocomplete)","evergreen how-to, no news"),("Discord AI ban wave (autocomplete)","no verifiable news source found today"),
 ("AI Christmas music/movies (autocomplete)","genre, not news")]:
  c.append(S(t,w))
json.dump(c,open('/home/claude/videos-repo/engine/data/cycles/2026-12-24/candidates.json','w'),indent=1,ensure_ascii=False);print(len(c),sum(1 for x in c if not x.get('screened')))
