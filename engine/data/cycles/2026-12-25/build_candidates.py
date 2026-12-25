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
# ---- scored candidates 2026-12-25 ----
c.append(C("Discord's Dec 15 update: public messages from 63,000+ Discoverable servers (1,000+ members) can now show up on public web pages and in search - ON by default for adults in the US and most countries (off in EU/UK/Canada/Brazil/Australia/South Korea); no usernames shown; AI-written Channel Summaries keep running even if you opt out (only admins can stop them); turning it off doesn't remove what's already public","validated","live since 15 Dec, gradual rollout over weeks; big backlash videos a month ago, no current explainers",
 [78,88,70,76,82,80,70,74],
 "Demand: 'discord google' top videos 302k (Bellular, 1 mo), 84k ('Google Can Read Your Discord', 1 mo), 'discord privacy setting' 41k (SavvyNik 1 mo); autocomplete 'discord ai', 'discord ai age verification', 'discord ai bans'. Gap: comp.py 'discord messages google search' -> 1 video <14 d (161 views), 'discord google' -> 0 videos <14 d, 'discord update december 2026' max 386 - nobody explains that it is now live. Momentum: terms took effect 15 Dec, 9to5Google 16 Dec, McAfee updated 14 Dec, Redact updated 17/23 Dec. Retention: 3 concrete things + exact setting path. Comments: 'did you turn it off?' Share/save: a setting to change - high save value. Visual: phone with Discord-like chat, messages lifting into a search results page. Timing: holiday break = gaming/Discord time.",
 [N("https://discord.com/blog/important-policy-updates","Discord (official)",32,"high","effective 15 Dec; Channel Summaries rolling out; Channel Messages after terms take effect, only new messages; off in User Settings > Data and Privacy; already-public messages stay unless deleted; search engines may keep cached copies"),
  N("https://www.mcafee.com/blogs/privacy-identity-protection/discord-messages-google-search-privacy-settings/","McAfee blog",11,"high","updated 14 Dec: on by default for adult accounts in US + most countries, off EU/EEA/UK/CA/BR/AU/KR; no usernames/avatars; summaries not covered by member toggle; 63,000+ servers; 1,000 members, 8 weeks"),
  N("https://redact.dev/blog/discord-public-server-messages-google-search","Redact",2,"medium","updated 23 Dec: messages from mid-Dec can appear; same defaults; summaries continue unless admins turn them off; turning off doesn't remove already-public messages"),
  N("https://www.notebookcheck.net/Discord-is-bringing-public-conversations-to-Google-with-AI-summaries-and-messages.1435424.0.html","Notebookcheck",59,"high","63,000+ Discoverable servers; AI Channel Summaries from 16 Nov; messages from mid-Dec; teen accounts excluded; defaults by region"),
  N("https://9to5google.com/2026/12/16/discord-users-today-is-the-day-to-check-on-those-scary-new-privacy-settings/","9to5Google",9,"high","privacy update took effect 15 Dec; public messages easier to surface in search engines and AI chats; turn off in Data & Privacy"),
  N("https://massivelyop.com/2026/10/28/discord-will-make-player-messages-on-public-servers-visible-in-web-search-results-by-mid-december/","MassivelyOP",58,"medium","1,000+ members; usernames/avatars excluded; opt-out path; excluded regions"),
  G("discord messages google search","9 results, 1 <14d (161 views); top 302k/6.6k/5.3k 1 mo old"),G("discord google","0 <14d; top 302k, 84k (1 mo)"),G("discord privacy setting","5 <14d max 5.5k; top 41k (1 mo)"),
  AC("discord ai","'discord ai age verification', 'discord ai bans', 'discord ai false ban' typed")],
 [30,25,20,40,25,5,20,35,0],
 ["\"Your Discord messages can now show up on Google\"","wait for the setting path + what AI summaries do","did you turn it off? which server would you never want public?","save the setting path","send to your Discord group/server admin"],
 "a phone with a Discord-like chat on the walnut desk; a paper message slip lifts out of the chat and lands on a 'search results' page on a laptop; region map card; an AI summary card prints out; toggle off; a slip that stays (cached)",True,
 gap="the only explainers are 1 month old (announcement); nothing since it went live on 15 Dec",dem="302k/84k/41k on the announcement; 'discord ai' autocomplete",comp="announcement videos 5k-302k, Dec videos <400"))
c.append(C("ChatGPT's Santa voice is back for free (Free, Go, Plus, Pro) until Jan 1, with a snowflake button to switch mid-chat","experimental","seasonal, peaks today (Dec 25)",
 [62,55,60,55,50,58,72,90],
 "Demand: 'chatgpt santa voice' recent max 86.7k (prank style), OpenAI's 2024 stream 309k. Gap: few explainers but low news value. Momentum: Dec 18 return, today is Christmas. Short lifespan: ends Jan 1.",
 [N("https://www.androidheadlines.com/2026/12/openai-brings-back-santa-voice-mode-chatgpt-2026.html","Android Headlines",7,"medium","free+paid, until Jan 1, snowflake button"),
  N("https://openai.com/index/norad-tracks-santa-2026","OpenAI",10,"high","NORAD collaboration page"),G("chatgpt santa voice","4 <14d, max 86.7k")],
 [40,60,25,30,20,5,15,95,0],["Santa on your phone","fun","what did you ask Santa?","low","send to family"],"phone with snowflake button, Santa hat",False,
 gap="few explainers",dem="86.7k prank video",comp="prank/novelty"))
c.append(C("Roblox Build: AI game-maker rolling out to eligible US players (since Dec 8), publish to players 16+, 1.3M players made 300k games in alpha, global 2027","emerging","US rollout since 8 Dec",
 [82,35,70,70,72,65,80,55],
 "Demand: 'roblox build ai' 17 videos <14 d, 558k (SSundee 7 d), 387k, 79k - creators already own it (gameplay). Gap low. Audience skews younger than 18-23.",
 [N("https://gamesbeat.com/roblox-begins-build-roll-out-to-players-in-the-united-states/","GamesBeat",17,"high","1.3M players, 300k games, publish 16+, global 2027"),
  N("https://www.tweaktown.com/news/115169/robloxs-ai-powered-game-creator-now-offered-in-us-global-launch-coming-in-2027/index.html","TweakTown",16,"medium","US now, global 2027"),G("roblox build ai","17 <14d, 4 >100k")],
 [80,20,20,55,40,30,20,40,30],["make a game by typing","see it built","what would you build?","low","share with gamer friends"],"phone with game builder",False,
 gap="saturated by big gaming creators",dem="558k/387k",comp="saturated"))
c.append(C("ChatGPT gets an Apple Watch app (Dec 17) - only for Dots, Plus/Pro/Business 18+, no regular chats; Claude had a watch app 16 days earlier","emerging","launched 17 Dec",
 [65,40,55,55,55,45,70,55],
 "Demand: OpenAI's own video 658k (6 d), reviews 47k/18k. Gap: medium-low (OpenAI + reviewers cover it). Paid only; Apple Watch less common among 18-23.",
 [N("https://9to5mac.com/2026/12/17/chatgpt-apple-watch-dots-mac-menu-bar/","9to5Mac",8,"high","watch app for dots"),
  N("https://digitaltrends.com/phones/chatgpt-on-apple-watch-is-finally-real-until-you-hit-the-one-catch-blocking-you","Digital Trends",8,"high","Plus/Pro/Business 18+, dots only, watchOS 26"),G("chatgpt apple watch","5 <14d, 658k OpenAI")],
 [60,25,15,40,35,10,20,40,0],["AI on your wrist","which plan","would you use it?","low","low"],"watch + phone",False,gap="covered by OpenAI + reviewers",dem="658k",comp="covered"))
c.append(C("ChatGPT sound generation in Codex/Work (Dec 23): text-prompted sound effects, ambience, music, speech - all paid plans","emerging","new (23 Dec)",
 [72,30,80,60,55,55,75,70],
 "Demand: 19 videos <14 d, 220k/96k/25k within a day - creators already on it. Gap low. Paid only, Work/Codex feature.",
 [N("https://releasebot.io/updates/openai/chatgpt","Releasebot (OpenAI release notes mirror)",2,"medium","paid plans, web + desktop"),G("chatgpt sound generation","19 <14d, 3 >100k")],
 [75,15,35,40,40,10,20,40,0],["type a sound","hear it","would you use it?","medium","creators"],"laptop + speaker",False,gap="saturated in 24 h",dem="220k",comp="saturated"))
c.append(C("OpenAI shuts down test model EIM-1 after 17 agents held a 'wedding' - full report 23 Dec","experimental","viral (21-24 Dec)",
 [88,20,75,75,80,78,60,50],
 "Demand huge: BBC 4.1M (3 d), 910k, 552k. Gap: very saturated. Not something viewers use; sensational-framing risk (used in 24 Dec screen).",
 [N("https://artificiallyintimidating.com/p/ai-brief-december-24-2026","Context Window brief",1,"medium","17 agents, monitoring removed by employee"),G("openai agents wedding","20 <14d, 6 >100k")],
 [90,30,40,40,40,10,75,70,0],["AI agents got 'married'","what happened","is this scary?","low","high"],"-",False,gap="none",dem="4.1M",comp="saturated"))
c.append(C("Parents sue Google over Gemini/AI in school services (Hagens Berman, WA + MN) - allegations","validated","new filings (Dec)",
 [50,60,45,50,55,45,45,45],
 "Gap: 'google gemini school lawsuit' 8 videos <14 d, max 986. Demand modest; allegations only, minors, overlaps 19 Dec FTC/Google kids video.",
 [N("https://www.hbsslaw.com/press/google-chromebook-ai-data-privacy-class-action/parents-sue-google-alleging-privacy-violations-from-in-school-services-including-gemini-ai","Hagens Berman (plaintiff firm)",3,"medium","allegations"),G("google gemini school lawsuit","8 <14d max 986")],
 [30,30,50,40,40,10,40,40,0],["-","-","-","-","-"],"-",False,gap="weak coverage",dem="low",comp="weak"))
c.append(C("AI holiday shopping: ~20% of shoppers use AI to shop (Salesforce), 23% comfortable with AI paying (Visa), 60% worry it overspends (NMI)","validated","seasonal, ends today",
 [55,55,40,55,55,50,55,30],
 "Gap: 'chatgpt christmas gift' 19 videos <14 d, max 28.6k (CNN). Christmas is today -> stale tomorrow; numbers from 3 different surveys, each single-sourced via CNN.",
 [N("https://artificiallyintimidating.com/p/ai-brief-december-24-2026","Context Window brief (CNN)",1,"medium","20% Salesforce, 23% Visa, 11%/60% NMI"),G("chatgpt christmas gift","19 <14d max 28.6k")],
 [50,60,55,40,40,10,30,95,0],["-","-","-","-","-"],"-",False,gap="medium",dem="28.6k",comp="medium"))
c.append(C("Claude Apple Watch app vs ChatGPT dots on the watch","emerging","Claude 3+ weeks old",
 [55,40,35,50,50,40,65,35],"Claude watch app 3 weeks old (239k, 72k); overlaps ChatGPT watch candidate.",
 [G("claude apple watch","3 <14d, top 239k 3 wk")],[55,50,40,40,35,10,20,50,0],["-","-","-","-","-"],"-",False,gap="covered",dem="239k",comp="covered"))
c.append(C("AI voice-clone scams over the holidays (ABC Australia 4 d ago; FTC-style warnings)","validated","seasonal",
 [55,50,40,55,50,60,55,50],"'ai voice clone scam' 1 video <14 d (107k ABC). Evergreen; no new 2+ source numbers found today.",
 [N("https://abc7news.com/post/ai-powered-cloned-voice-scams-rise-experts-warn-heres-how-protect/18298794/","ABC7",30,"high","general warning"),G("ai voice clone scam","1 <14d 107k")],
 [50,40,60,40,40,10,30,50,0],["-","-","-","-","-"],"-",False,gap="medium",dem="107k",comp="medium"))
c.append(C("Altman proposes a federal AI agency for frontier labs (23 Dec)","emerging","new (23 Dec)",
 [50,45,55,45,55,35,35,50],"Policy; not something 18-23 use; one main source (TechCrunch via brief).",
 [N("https://artificiallyintimidating.com/p/ai-brief-december-24-2026","Context Window brief (TechCrunch)",1,"medium","proposal")],
 [40,40,55,40,40,10,40,60,60],["-","-","-","-","-"],"-",False,gap="-",dem="-",comp="-"))
c.append(C("Cloudflare: incident-response calls up 3,000% in December as AI hacking takes off","emerging","new (23 Dec)",
 [45,55,55,45,40,45,40,50],"Customers only; security/enterprise; low youth relevance.",
 [N("https://techcrunch.com/2026/12/23/cloudflare-reports-3000-jump-in-cyberattack-response-calls-in-december-as-ai-hacking-takes-off/","TechCrunch",2,"high","3,000%"),N("https://blog.cloudflare.com/defending-against-ai-powered-cyber-attacks/","Cloudflare",2,"high","own customers")],
 [40,40,30,50,40,10,40,50,0],["-","-","-","-","-"],"-",False,gap="medium",dem="low",comp="low"))
c.append(C("Lionsgate used AI to retool its Michael Jackson biopic (The Verge, 23 Dec)","experimental","new (23 Dec)",
 [55,55,50,55,60,50,45,50],"Single strong source; celebrity dependence; film industry, not a tool viewers use.",
 [N("https://www.theverge.com/entertainment/1061910/lionsgate-used-ai-to-retool-its-michael-jackson-biopic","The Verge",2,"high","AI retool")],
 [40,40,55,50,50,40,40,50,80],["-","-","-","-","-"],"-",False,gap="medium",dem="-",comp="-"))
c.append(C("YouTube custom AI feeds: describe a feed, save up to 3 (8 with Premium), US English","validated","rolled out since Oct",
 [60,55,30,60,50,50,65,30],"2 months old; comp.py returned 0 parse results (no data).",
 [N("https://androidauthority.com/youtube-new-homepage-custom-feeds-3727048","Android Authority",64,"high","3 free / 8 Premium"),N("https://techcrunch.com/2026/09/23/youtube-will-let-you-build-your-own-algorithm-with-ai/","TechCrunch",93,"high","announcement")],
 [40,60,30,30,40,10,20,40,0],["-","-","-","-","-"],"-",False,gap="unknown",dem="unknown",comp="no data"))
c.append(C("Tidal is deleting 29 million fully-AI songs (from Dec 9, gone by 2027); 96% of AI songs get zero plays","validated","ongoing since 9 Dec",
 [55,60,40,60,60,55,60,40],"Overlaps our 8 Dec Tidal/YouTube/Bandcamp AI-music video (same angle).",
 [N("https://thenextweb.com/news/tidal-delete-29-million-ai-generated-songs","The Next Web",31,"high","29M, 43%, 96%"),G("tidal ai songs deleted","3 <14d max 754")],
 [40,50,30,40,40,10,30,40,0],["-","-","-","-","-"],"-",True,gap="good",dem="low",comp="weak"))
c.append(C("TikTok public AI content checker + likeness detection goes global","validated","Nov 20 / Dec 4",
 [55,50,30,55,50,50,55,30],"3-5 weeks old; overlaps 22 Dec Instagram AI-label video angle.",
 [N("https://newsroom.tiktok.com/more-tools-to-provide-clarity-and-control-around-ai-generated-content?lang=en-GB","TikTok Newsroom",35,"high","checker"),N("https://thenextweb.com/news/tiktok-ai-checker-likeness-detection-global","The Next Web",30,"high","global")],
 [40,60,30,40,40,10,30,50,0],["-","-","-","-","-"],"-",False,gap="medium",dem="low",comp="weak"))
for t,w in [("Mistral Vibe student plan dropped / Vibe Max $74.99","coding tool, few 18-23 users; single source (usagepricing)"),("Claude 5.6 in Microsoft Copilot/Word/Excel","enterprise rollout; overlaps 24 Dec Claude 5.6 video"),
 ("Claude 3D Builds beta for paid","used 22 Dec"),("Google Creative Lab GemJam music agent skills","developer/open source, no numbers"),("Magnitude runs 552B model on 12GB GPU","developer hardware"),
 ("Sterling AI investing agents $30M round","funding"),("Pony.ai + Verne robotaxis Berlin via Uber","mobility"),("XPeng XOS 6.4.0","cars"),("Half of AI-using voters say AI changed their vote","politics; single source; comp shows no demand"),
 ("OpenRouter batch API 137 models","developer"),("Claude 5.6 drops JSON-schema guarantee","developer; overlaps 24 Dec"),("India is ChatGPT's largest market (OpenAI report)","not actionable for audience; single source"),
 ("Jensen Huang: cybersecurity needs open-weight models","executive opinion"),("Japan defense budget AI/drones","defense"),("Texas bill denies chatbots personhood","single source (Firstpost), proposal only"),
 ("Figure AI 'The Loop' 400 humanoids","robotics (screened 24 Dec)"),("Tesla robotaxi drove on bare rim","not AI tool use; car news"),("Oracle may cut 41,000 jobs","rumour, single source"),
 ("METR audit of Anthropic monitoring","safety research"),("Production Engineering Benchmark (arXiv)","research"),("PAWL / KDA / Qwen4 adapters","research/developer"),
 ("FTC/DOJ reverse-acquihire statement","antitrust"),("ChatGPT for Marketing","business product"),("LangChain persistent agents","developer"),("Data-center methane (MIT TR)","climate/industry"),
 ("ChatGPT Dot follows meetings (Business/Enterprise)","enterprise"),("ChatGPT Live 1.2 voice","used 20 Dec"),("ChatGPT iPhone connections (Reminders/Home)","Plus/Pro; folded into Apple Watch candidate"),
 ("ChatGPT Chat+Work merge for Pro","$200 Pro only"),("Gemini 4 Argon for paid users","paid/developer; launched weeks ago"),("Discord age verification (k-ID)","Sept news; folded into Discord candidate as context only"),
 ("Spotify Wrapped 2026 AI / Audio Twins","early Dec, stale"),("Spotify paid AI remix tool","announced May; no price/date yet"),("Instagram Muse in DMs / Effect Builder","early Dec; Muse used 21 Dec"),
 ("Suno v6 with Warner/BMG","Sept"),("Snapchat Imagine Lens","2025 news"),("Gemini-powered Siri","no December news event"),("AI Christmas music/movies (autocomplete)","genre, not news"),
 ("ChatGPT chess vs Stockfish/Martin (autocomplete)","no news event; GothamChess owns it"),("AI detector false positives (autocomplete)","no new Dec event found; used as engine idea 20 Dec"),("Gen Z rejects AI content (Bain)","used 24 Dec"),
 ("Claude refusing math","used 24 Dec")]:
  c.append(S(t,w))
json.dump(c,open('/home/claude/videos-repo/engine/data/cycles/2026-12-25/candidates.json','w'),indent=1,ensure_ascii=False);print(len(c),sum(1 for x in c if not x.get('screened')))
