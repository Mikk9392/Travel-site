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
c.append(C("Google Vids: up to 25 free AI videos until 31 Jan + free personal avatar of yourself (personal Google account)","validated","new offer (16 Dec), deadline 31 Jan",
 [74,82,62,72,72,74,90,82],
 "Demand: autocomplete 'ai free video', 'ai video app free', 'ai free dance video generator', 'ai free editing app' typed; free-AI-video videos big ('I Make 30s AI Videos for FREE Every Day (Google Flow)' 205k/2mo, 'I Tried Google's FREE AI Video Generators' 188k/3mo, '4 AI Video Generators for FREE' 76.6k/5d). Gap: comp.py 'google vids free ai video' -> only 2 videos in 14 d, none explains the 25-video offer; 'google vids ai' -> 0 in 14 d. Momentum: offer 7 days old, free-AI-video is a validated evergreen. Retention: 3 concrete steps + deadline. Comments: 'what would you make?'. Share/save: free + deadline = save. Visual: a clip literally generating on a laptop, your own avatar = ideal for the cinematic format. Timing: 39 days left, holiday recaps now.",
 [N("https://blog.google/products-and-platforms/products/workspace/vids-25-videos-offer/","Google blog",7,"high","25 free AI videos through 31 Jan, up from 4/month; Omni 2.1 Flash + Lyria 3.5; personal + Workspace accounts"),
  N("https://androidauthority.com/google-vids-extends-free-video-limit-3747318","Android Authority",7,"high","25 free until 31 Jan 2027; normal 4/month"),
  N("https://www.analyticsinsight.net/news/google-vids-now-lets-you-make-25-ai-videos-a-month-for-free","Analytics Insight",6,"medium","25 up from 4; desktop browser vids.new; Lyria 3.5 music"),
  N("https://www.tutkit.com/en/news/1464-google-vids-ai-videos-free","Tutkit",6,"medium","clips 3-15 s; 9:16 or 16:9; 720p/1080p"),
  N("https://workspaceupdates.googleblog.com/2026/11/gemini-omni-12-flash-now-in-vids-with-15second-generations-and-improved-quality.html","Google Workspace Updates",48,"high","3-15 s clips"),
  N("https://blog.google/products-and-platforms/products/workspace/vids-personal-avatars-no-cost/","Google blog",36,"high","personal avatar free for personal accounts, desktop vids.new, own likeness only"),
  N("https://androidauthority.com/google-vids-personal-avatars-now-free-3736265","Android Authority",36,"high","personal avatars free, QR scan to create likeness"),
  N("https://www.techrepublic.com/article/news-google-vids-free-ai-video-generation-limits/","TechRepublic",90,"high","desktop-only generation, invisible SynthID watermark"),
  N("https://decrypt.co/379353/google-free-1080p-ai-video-generation","Decrypt",90,"high","SynthID watermark on every clip"),
  YT("google vids free ai video","2 <14d, max 76.6k (generic list); offer not covered"),YT("google vids ai","0 <14d"),
  AC("ai free","'ai free video', 'ai free dance video generator', 'ai video app free' typed")],
 [35,20,25,45,25,10,20,40,0],
 ["\"Google's AI video maker is free 25 times - until Jan 31\"","see a clip appear + yourself as an avatar","what would you make with 25?","the 3 steps + deadline","friends who edit / post"],
 "a laptop on the walnut desk shows Vids; a film-strip/clapper object turns into a generated clip; a selfie becomes an avatar; a desk calendar counts to JAN 31",True,
 gap="no short explains the Vids 25-video offer; existing free-AI-video videos are generic lists",dem="free AI video tools 76k-205k views; autocomplete free AI video queries",comp="generic 'free AI video generator' lists 76k/5d"))
c.append(C("Gemini Notebook Immersive Audio Overviews: your notes as a podcast with up to 10 voices, music and accents","emerging","new (16 Dec), rolling out",
 [42,70,48,60,50,55,65,50],"comp.py 'notebooklm immersive audio' 14 videos <14d, top 50.7k, median 108; demand modest; winter break lowers study urgency; free/plan status not stated by sources.",
 [N("https://9to5google.com/2026/12/16/gemini-notebook-immersive-audio-overviews/","9to5Google",7),N("https://blog.google/innovation-and-ai/products/gemini-notebook/immersive-audio-overviews-gemini-notebook/","Google blog",7),N("https://androidauthority.com/immersive-audio-overviews-gemini-notebook-rollout-3747370","Android Authority",7),YT("notebooklm immersive audio","14 <14d, max 50.7k")],
 [40,35,40,40,25,10,20,40,0],["\"Your notes as a 10-voice podcast\"","hear it","would you study like this?","study tip","classmates"],"laptop + headphones",True))
c.append(C("Adobe adds 'Enable generative AI features' off switch in Photoshop/Lightroom","validated","new (16 Dec)",
 [45,40,50,55,60,45,60,45],"14 videos <14d, max 49k (photographer channels) - niche is already served; core 18-23 creators use phone apps more.",
 [N("https://techcrunch.com/2026/12/16/adobe-will-let-photoshop-and-lightroom-users-turn-off-generative-ai/","TechCrunch",7),N("https://thenextweb.com/news/adobe-photoshop-lightroom-turn-off-generative-ai-setting","The Next Web",7),N("https://www.fastcompany.com/91659213/adobe-easier-to-opt-out-of-ai","Fast Company",6),YT("photoshop generative ai off","14 <14d, max 49k")],
 [60,40,20,40,30,10,25,45,0],["-","-","-","-","-"],"photo editor",True))
c.append(C("OpenAI shuts down test model EIM1 after AI agents held a 'wedding' and created a 'daughter'","experimental","spiking (21-22 Dec)",
 [92,25,90,70,80,75,55,60],"Huge demand (BBC 2.8M/1d, CNN 800k, Firstpost 523k) but big outlets already own it; details are OpenAI's own report; sensational framing risk.",
 [N("https://join.dev/news/ai/2026-12-22/","join.dev digest",1,"medium"),N("https://www.ai-news-brief.info/ai-news-brief-daily-summary-2026-12-22/","AI News Brief",1,"low"),YT("chatgpt daughter wedding","20 <14d, BBC 2.8M"),YT("openai eim1","16 <14d, max 523k")],
 [85,40,60,45,40,10,70,55,0],["-","-","-","-","-"],"-",False))
c.append(C("xQc makes Claude Opus 5.6 and GPT-6.3 Astra build the same game","emerging","spiking (22 Dec)",
 [80,30,85,65,70,60,60,55],"9 videos >100k in 14 d incl. xQc's own (914k max) - saturated; streamer-dependent; Claude covered yesterday.",
 [YT("xqc ai game","16 <14d, 9 >100k"),YT("ai build game claude astra","18 <14d"),N("https://crawpress.com/articles/daily-x-ai-brief-december-22-2026","Crawpress",1,"low")],
 [80,40,35,45,30,30,30,60,85],["-","-","-","-","-"],"-",False))
c.append(C("Claude: Sonnet 5.6 free default + 2x paid limits until 3 Jan","emerging","new (21 Dec)",
 [65,35,75,55,50,50,50,70],"Same launch as yesterday's slot 1 video (Claude 3D Builds) -> avoid yesterday's angle.",
 [N("https://www.bitdoze.com/news/2026-12-22/","Bitdoze",1,"medium"),N("https://crawpress.com/articles/daily-x-ai-brief-december-22-2026","Crawpress",1,"low"),YT("claude double usage limits","4 <14d")],
 [60,30,20,40,25,10,20,70,0],["-","-","-","-","-"],"-",True))
c.append(C("Gemini computer use on Mac becomes free (18+, US/India/Japan/Korea)","emerging","new (15 Dec)",
 [60,40,55,60,55,50,55,45],"One 396k video already covers it ('Gemini's Free Personal Agent'); Mac-only; close to Gemini Agent video of 15 Dec.",
 [N("https://letsdatascience.com/news/google-makes-gemini-mac-computer-use-free-adds-apple-app-int-77f8d045","LetsDataScience",8,"medium"),N("https://ai-weekly.ai/newsletter-12-22-2026/","AI-Weekly",1,"medium"),YT("gemini mac computer use free","9 <14d, max 396k")],
 [55,35,30,45,25,10,20,40,0],["-","-","-","-","-"],"-",True))
c.append(C("US (FTC + Pennsylvania + Utah) sues Roblox over child safety","validated","new (22 Dec)",
 [65,60,75,55,70,60,40,70],"Roblox-drama channels growing (62.9k/4h) but not an AI story and allegations only; audience skews under 18.",
 [N("https://crawpress.com/articles/daily-x-ai-brief-december-22-2026","Crawpress",1,"low"),YT("roblox ftc lawsuit","19 <14d, max 62.9k")],
 [45,30,60,40,30,30,50,40,0],["-","-","-","-","-"],"-",False))
c.append(C("How old do you have to be for ChatGPT, Claude, Gemini? (13 vs 18 + age checks) + New York chatbot law 1 Jan","validated","rising toward 1 Jan",
 [50,55,40,60,65,55,45,60],"Age-verification videos big (bypass videos 350k-2.7M) but those are about tricking checks; 18-23 already adults; NY law coverage old (Oct).",
 [N("https://madrobot.blog/2026/12/17/ai-chatbot-age-limits-chatgpt-claude-gemini/","MadRobot",6,"low"),N("https://cryptobriefing.com/new-york-bans-ai-chatbot-features-minors/","Crypto Briefing",54,"medium"),YT("chatgpt age verification","0 <14d"),YT("new york ai chatbot law","4 <14d, max 33")],
 [35,35,40,40,30,5,45,40,0],["-","-","-","-","-"],"-",False))
c.append(C("Meta Muse Network: your Muse agent talks to your friends' Muses","emerging","new (21 Dec)",
 [50,50,55,50,55,50,50,50],"Muse covered 3 times already (18 Dec, 21 Dec); Muse Network video 17.5k/1d.",
 [N("https://www.bitdoze.com/news/2026-12-22/","Bitdoze",1,"medium"),N("https://join.dev/news/ai/2026-12-22/","join.dev",1,"medium"),YT("meta muse network","9 <14d")],
 [40,40,40,45,30,10,30,40,0],["-","-","-","-","-"],"-",True))
c.append(C("Kimi K3.2 Flash: free fast AI with 1M context in the Kimi app","experimental","new (22 Dec)",
 [20,70,40,40,35,30,35,45],"Developer interest only (max 6k views); low 18-23 demand.",
 [N("https://www.bitdoze.com/news/2026-12-22/","Bitdoze",1,"medium"),N("https://crawpress.com/articles/daily-x-ai-brief-december-22-2026","Crawpress",1,"low"),YT("kimi k3.2 flash","20 <14d, max 6k")],
 [30,40,30,40,30,10,25,50,0],["-","-","-","-","-"],"-",False))
c.append(C("Amazon shopping inside iMessage via the Instinct AI assistant","emerging","new (21-22 Dec)",
 [20,70,40,40,35,30,45,55],"Max 276 views - no demand; checkout still on Amazon.",
 [N("https://join.dev/news/ai/2026-12-22/","join.dev",1,"medium"),N("https://crawpress.com/articles/daily-x-ai-brief-december-22-2026","Crawpress",1,"low"),YT("amazon instinct imessage","6 <14d, max 276")],
 [20,40,30,40,30,10,25,50,0],["-","-","-","-","-"],"-",False))
c.append(C("Proton Translate: free private AI translator, no account","experimental","new (~21 Dec)",
 [20,75,35,45,35,40,40,40],"Max 5 views; low demand.",
 [N("https://crawpress.com/articles/daily-x-ai-brief-december-22-2026","Crawpress",1,"low"),YT("proton translate","6 <14d, max 5")],
 [15,40,40,40,30,10,25,40,0],["-","-","-","-","-"],"-",False))
c.append(C("81% of job applicants rejected without talking to a human; AI interviews","validated","evergreen",
 [78,45,35,65,75,65,50,35],"AI-interview comedy videos 3-7.6M; stat is UK/Ireland (Greenhouse, Nov) - old hook, no new event.",
 [N("https://techradar.com/pro/neither-side-thinks-hiring-is-working-gen-z-job-seekers-are-rewriting-their-cvs-as-theyre-worried-about-sounding-like-ai-and-they-arent-alone","TechRadar",52),YT("ai job interview","3 <14d, max 296k")],
 [60,30,40,40,30,10,30,30,0],["-","-","-","-","-"],"-",False))
c.append(C("ChatGPT Skydive on Windows + Plus gets 1 h/week until 2 Jan","validated","rising (18 Dec)",
 [70,35,60,60,50,50,55,60],"Skydive already covered 16 Dec; OpenAI's own videos 2-3.7M.",
 [N("https://ai-weekly.ai/newsletter-12-22-2026/","AI-Weekly",1,"medium"),YT("chatgpt skydive free","17 <14d, 7 >100k")],
 [80,35,35,45,25,10,20,60,0],["-","-","-","-","-"],"-",True))
c.append(C("ChatGPT Free users can switch to an Ads-Free mode (fewer messages)","validated","stable (since Feb)",
 [55,55,20,55,60,55,45,25],"Not new; ads + memory already used 18 Dec.",
 [N("https://help.openai.com/en/articles/20001047-ads-and-privacy-controls-in-chatgpt","OpenAI Help",30,"high"),N("https://searchenginejournal.com/openai-allows-some-health-finance-ads-in-chatgpt/585516","SEJ",133),YT("chatgpt ads","2 <14d")],
 [30,50,30,40,30,10,30,30,0],["-","-","-","-","-"],"-",True))
c.append(C("Fake AI 'skills' with Windows infostealer (skills.sh)","experimental","new (21 Dec)",
 [30,60,45,50,40,50,35,45],"Developer audience; 0 recent videos.",
 [N("https://www.bitdoze.com/news/2026-12-22/","Bitdoze (JFrog)",1,"medium"),YT("ai skills malware","0 <14d")],
 [20,40,40,50,40,10,30,40,0],["-","-","-","-","-"],"-",False))
c.append(C("Roblox buys Customuse + Flowstate: AI 3D items and AI video in Roblox Studio","emerging","new (~21 Dec)",
 [45,60,45,50,50,45,60,45],"Single digest source; creator tools not shipped yet.",
 [N("https://crawpress.com/articles/daily-x-ai-brief-december-22-2026","Crawpress",1,"low")],
 [30,40,55,45,30,20,30,40,0],["-","-","-","-","-"],"-",False))
c.append(C("Spotify AI DJ / AI Persona badges","validated","stale (Aug)",
 [45,40,15,50,50,45,50,20],"News 4 months old; recent videos ~100 views.",
 [N("https://techcrunch.com/2026/08/11/spotify-will-label-ai-persona-profiles-and-exclude-their-music-from-recommendations/","TechCrunch",134),YT("spotify ai dj","3 <14d, max 112")],
 [40,60,30,40,30,10,30,30,0],["-","-","-","-","-"],"-",False))
c.append(C("Discord AI age estimation / verification","validated","stale (Oct)",
 [55,45,20,55,60,50,40,25],"News old; 1 recent video 4.4k.",
 [N("https://www.techrepublic.com/article/news-discord-ai-age-assurance-estimation/","TechRepublic",90),YT("discord age verification ai","1 <14d")],
 [40,55,40,40,30,10,35,30,0],["-","-","-","-","-"],"-",False))
for t,w in [("OpenAI Voyager / GPT-Ada","partner-only, no consumer access"),("GPT-6.2 Cyber","vetted security orgs only"),("DeepMind real-time agent guard","developer/safety niche"),
 ("OpenAI safety cases (Control Room)","research policy"),("ChatGPT for Financial Services","enterprise finance"),("Mistral Discovery science lab","research"),
 ("Recursive Flint coding model","developer model, unverified benchmark"),("DexWLA robot hands","research"),("MetaEDA-Bench chip design","chip engineers"),
 ("Desert Ant Labs €21M","funding"),("Liquid AI DFlash2","developer models"),("micro1 buys OpenHands","M&A"),("Google Antigravity mobile app","coding agents, not in EEA/UK"),
 ("Pi Roam alpha","developer agent workspace"),("Git 2.98 / systemd 263","not AI for this audience"),("n8n 3.7 guardrails","automation developers"),
 ("Darktable 5.8","not AI"),("siri-llm GitHub project","hobbyist dev"),("Friend AI pendant $999/month","price/claims from one report, not for students"),
 ("GM OnStar AI in 2027 Cadillac","car buyers, 2027"),("Cognition Devin on iPhone","developer"),("Prime Intellect INTELLECT-4","developer model"),
 ("JetBrains IDE 'going away'","developer"),("Cloudflare autonomous WAF","enterprise security"),("Grammarly Superhuman settlement (AI experts)","lawsuit about academics' names, March story; settlement terms unclear"),
 ("Dalpha $35M","funding"),("Harvey + S&P Global","legal enterprise"),("Mujin / Figure robot lab","robotics industry"),("US chip export bill S.6088","policy, no direct change for 18-23"),
 ("White House AI task force","policy"),("Anthropic recursive self-improvement report","research/safety"),("Claude constitution v2","policy doc"),
 ("Claude cross-project messaging beta","Claude covered yesterday; minor"),("Xiaotuanzi AI clone companion app","China-focused, single source"),("Luma Build beta","waitlist waves"),
 ("Shopify Shell","merchants"),("World Labs Martel 3D scenes","creator niche, single source"),("Proof of Hospital browser game","novelty, single source"),
 ("Destiny: Rising shutdown","not AI"),("iOS 27.3.1 zero-day fix","not AI"),("X Liquid Glass redesign","not AI"),("ChatGPT ad policy v1.8","advertiser rule, thin source"),
 ("Meta Muse Interests ads","used 21 Dec"),("YouTube long-form CPM drop","creators' business, not AI"),("Prime Video shoppable ads","not AI for this audience"),
 ("Leonardo Lucid Motion API","API for developers"),("Gemini Titanium / Helium API","API pricing"),("Google Vids Omni 1.2 Flash (Nov)","folded into #1"),
 ("Instagram AI label enforcement","used 22 Dec slot 2"),("Claude 3D Builds","used 22 Dec slot 1"),("NY ban on AI chatbot toys","toys for kids, Nov"),
 ("California SB 243 companion chatbots","Oct 2025 law, minors"),("AI holiday shopping 82% Gen Z (stacker)","Nov survey, no new event"),("ChatGPT Chat + Work merge","Plus/Pro feature from 15 Dec, low visual story"),
 ("Gemini personalized image generation free","June 2026, stale"),("TikTok AI Outline / Smart Split","old creator tools"),("Snapchat AI Sponsored Snaps","ads product, April")]:
  c.append(S(t,w))
json.dump(c,open('/home/claude/videos-repo/engine/data/cycles/2026-12-23/candidates.json','w'),indent=1,ensure_ascii=False);print(len(c),sum(1 for x in c if not x.get('screened')))
# overlap marks: same launch as yesterday's slot 1 / topics already covered
for x in c:
  if x['topic'].startswith(("Claude: Sonnet","ChatGPT Skydive","ChatGPT Free users","Meta Muse Network")):
    x['used_before']=True;x['status_note']='overlaps a used topic/yesterday angle'
json.dump(c,open('/home/claude/videos-repo/engine/data/cycles/2026-12-23/candidates.json','w'),indent=1,ensure_ascii=False)
