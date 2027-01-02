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
D='2027-01-02'
c=[]
# 1 Roblox Build money
c.append(C("Roblox Build: one sentence -> a whole game (AI agents make world, scripts, music; US since 8 Dec, 9+ with age check, global 2027). 1.3M players already published 300k+ games. Build games first reach only age-checked 16+ players. Cashing out (DevEx) needs 13+ and 30,000 earned Robux (~$114 at $0.0038). Twist: everyone got the same tool - 300k games compete","validated","'make a roblox game with AI' wave: 3 videos >100k in 14 d, Claude-Roblox streams 404k in 2 d",
 [92,78,80,80,84,78,82,60],
 "Demand: comp 'roblox build' 6 <14 d, 3 >100k (steak 'Making a ROBLOX GAME with CLAUDE' 404k in 2 d, 'I Used Claude AI To Make HACKS' 357k in 2 d), 'I Build Roblox Games With Claude. They Made $15,000' 135k in 8 d, 'AI Built My Roblox Game in 2 Hours - It Made $1,000 in 7 Days' 1.91M in 3 w; 'make roblox game with ai' median 217k; autocomplete 'claude ai' -> 'claude ai roblox', 'claude ai roblox game', 'claude ai roblox studio', 'roblox ai' -> 'roblox ai game maker', 'roblox ai slop'. Gap: all hits are money-claim/hype or tutorials; none says who can use Build, who can play the games or what it takes to get paid (no short on DevEx minimum). Momentum: rising (xQc Claude-Roblox stream coverage, 2-day-old hits). Retention: money question held to point 3. Comments: 'would you try it?' Share: send to the friend who wants a side hustle. Visual: phone Build tab -> a tiny game world assembling on the desk; Robux coins stack to 30,000. Timing: launch 25 d old, not date-bound.",
 [N("https://beebom.com/roblox-build-ai-tool-launches-in-the-us/","Beebom",24,"medium","US 8 Dec, 9+ age-verified, 1.3M players 300k games, 16+ first, global 2027"),
  N("https://www.dexerto.com/roblox/roblox-faces-backlash-over-ai-tool-that-lets-players-create-games-with-text-prompts-3435204/","Dexerto",24,"high","US rollout 8 Dec, agents, 1.3M/300k, 16+, 'Roblox Slop' backlash"),
  N("https://startupfortune.com/roblox-opens-its-build-ai-game-maker-to-us-kids-as-young-as-9/","Startup Fortune",24,"medium","9+, 5 alpha markets, 1.3M/300k, 16+ default, free start + Robux top-ups, game passes need approval"),
  N("https://i10x.ai/news/roblox-build-ai-game-maker-us-rollout-age-rules-robux-cost","i10x",25,"medium","free to start, weekly allowance, Robux for more, paid items need approval, 16+"),
  N("https://en.help.roblox.com/hc/en-us/articles/13061189551124-Developer-Exchange-Help-and-Information-Page","Roblox Help (official)",3,"high","DevEx 13+, $0.0038 per Robux, US 18+ rate $0.0054"),
  N("https://lootbusters.me/blog/roblox-devex-rate","LootBusters",46,"medium","$0.0038, 30,000 minimum = $114, 13+"),
  N("https://www.robuxy.app/blog/roblox-devex-rates-creator-economy-guide","Robuxy",30,"low","30,000 Robux minimum, $0.0038"),
  N("https://www.dexerto.com/twitch/xqc-is-building-a-roblox-game-with-claude-and-his-ai-workers-already-took-a-break-to-play-it-3436077/","Dexerto",3,"high","xQc building a Roblox game with Claude"),
  YT("roblox build","6 <14d, 3 >100k, median 92k"),YT("make roblox game with ai","8 <14d, 4 >100k, median 217k"),YT("roblox ai game maker","3 <14d"),AC("claude ai","claude ai roblox / roblox game / roblox studio")],
 [40,25,15,50,45,5,20,30,20],[88,80,84,70,82],"Phone on a walnut stand showing a Build-like tab; a small voxel game world builds itself on the desk (blocks fly in); Robux-like gold coins stack toward 30,000; an age gate '16+' plaque",True,False,
 "Hype videos claim $1,000-$15,000; no short explains who can use Build, who sees the games, or the 30,000-Robux cash-out minimum","Claude-Roblox 404k/357k in 2 d; $1,000 video 1.91M; autocomplete claude ai roblox","hype + tutorials, no explainer"))
# 2 ChatGPT desktop code upload
c.append(C("ChatGPT desktop app uploaded uncommitted code + untracked files (even .env) to an OpenAI analytics endpoint after any prompt in a Git folder, with analytics and training off, since a June update; found by Mooth 31 Dec, OpenAI (Sottiaux) confirmed, disabled, deleting data; Free/Plus/Pro affected","validated","31 Dec - 1 Jan",
 [50,70,88,70,70,72,60,85],
 "Demand: 'chatgpt sent code to openai' 4 <14 d, max 4.5k (8 h); 'chatgpt desktop privacy' max 2.1k. Gap: only small channels. Audience: mostly coders/CS students - narrower. Pattern overlap: Claude Desktop device check video 29 Dec (same 'desktop app quietly sent data' angle). Facts 2+: SiliconANGLE, iPhone in Canada, IBTimes SG.",
 [N("https://siliconangle.com/2026/12/31/chatgpt-desktop-bug-sent-users-code-to-openai-servers/","SiliconANGLE",1,"high",""),N("https://iphoneincanada.ca/2027/01/01/chatgpts-mac-app-sent-users-code-to-openai-with-privacy-settings-off","iPhone in Canada",1,"medium",""),
  N("https://www.ibtimes.sg/just-typed-hi-2-seconds-later-chatgpt-secretly-sent-private-code-passwords-openai-despite-98319","IBTimes SG",1,"medium",""),YT("chatgpt sent code to openai","4 <14d, max 4.5k"),YT("chatgpt desktop bug code","6 <14d, max 25")],
 [25,25,20,40,40,5,35,55,10],[80,70,72,55,65],"Laptop with a code folder; paper files slide out into an envelope",True,False))
# 3 NY age checks
c.append(C("New York SAFE for Kids Act from 25 Jan 2027 (+ California age signals from 1 Jan): to keep an algorithmic feed you must prove you're 18 (selfie/video age estimation, email/phone inference or ID; one non-ID option required); under-18 get following-only chronological feeds + no feed notifications 12-6 am; rules allow up to 15% of 17-year-olds misjudged","validated","in force 25 Jan",
 [62,75,65,72,78,72,62,80],
 "Demand: 'age verification selfie social media' 'Age Verification is Making the Internet More Dangerous' 46k in 5 d; 'new york age verification social media' 1 <14 d (ABC7 2k). Gap: no youth-facing explainer. Overlap: law angle 31 Dec x2 + 1 Jan candidate; NY only. EFF claim 18-20 hit hardest: only Proton - dropped.",
 [N("https://proton.me/blog/california-new-york-online-age-check","Proton",5,"medium",""),N("https://www.zwillgen.com/privacy/new-yorks-final-rules-for-kids-set-a-new-benchmark-for-age-assurance/","ZwillGen",150,"high",""),
  N("https://www.biometricupdate.com/202607/new-york-puts-accuracy-minimums-for-age-assurance-into-effect-with-safe-for-kids-act","Biometric Update",157,"high",""),N("https://cybernews.com/news/new-york-algorithmic-feeds-age-verification/","Cybernews",157,"medium",""),YT("new york age verification social media","1 <14d"),YT("age verification selfie social media","1 <14d 46k")],
 [30,30,25,45,45,5,25,30,0],[74,66,78,55,70],"Phone feed flips to chronological; selfie age-scan frame",True,False))
# 4 AI glasses exam cheating
c.append(C("AI smart glasses in exams: South Korea's Suneung - glasses checked, shirt buttons sealed with stickers, 111 device violations; HKUST test: AI-glasses answers scored 92.5% (top 5 of 100+); universities move to oral/in-person exams","emerging","Dec (Suneung mid-Nov)",
 [70,72,45,80,80,78,85,55],
 "Demand: 'smart glasses exam cheating' median 76k (no <14 d), BBC Learning English 134k in 1 mo. Gap: 0 videos in 14 d. Momentum low (Suneung 7 weeks ago). 111 violations only The Conversation; 92.5% only THE -> facts not 2+.",
 [N("https://www.educationnewscanada.com/article/education/level/university/1/1234243/ai-cheating-from-smart-glasses-to-wireless-earphones-forces-south-korea-to-redesign-national-exams.html","The Conversation via ENC",16,"medium",""),N("https://www.timeshighereducation.com/node/744796","Times Higher Education",119,"high",""),
  N("https://digitaltrends.com/cool-tech/exam-halls-are-putting-stickers-on-shirt-buttons-because-ai-cheating-has-gone-global","Digital Trends",45,"high",""),YT("smart glasses exam cheating","0 <14d"),YT("ai cheating exam glasses","0 <14d")],
 [30,35,50,45,45,5,20,40,0],[86,76,80,50,72],"Glasses on an exam sheet, sticker on a shirt button",False,False))
# 5 Spotify AI remix add-on
c.append(C("Spotify AI remixes/covers add-on: FT reports Feb/Q1 launch for ~$4-5 extra on Premium; users hostile","emerging","FT report 2 Nov",
 [65,55,40,62,74,62,60,45],"Demand: 'spotify ai remix' LMGClips 63k (1 mo); autocomplete 'spotify ai remix'. Not official, 2 months old, single primary source (FT).",
 [N("https://techradar.com/audio/spotify/who-wants-this-spotifys-ai-powered-remix-and-covers-feature-is-tipped-for-a-february-launch-but-it-could-cost-you-usd5-extra-and-users-arent-happy","TechRadar",61,"high","FT via Android Authority"),YT("spotify ai remix","2 <14d")],
 [30,40,60,40,45,25,40,40,20],[72,62,76,50,66],"Phone Spotify-like, remix dial",False,False))
# 6 Spotify Actions
c.append(C("Spotify tests Actions (beta, Premium): edit an existing playlist with instructions, recurring ('add 5 tracks every Monday')","emerging","27 Dec",
 [45,60,55,55,50,50,60,55],"Demand: generic playlist results dominate; single source Foro3D + Reddit.",
 [N("https://foro3d.com/en/2026/diciembre/spotify-prueba-actions-para-gestionar-playlists-con-instrucciones-de-i.html","Foro3D",6,"low",""),YT("spotify actions playlist","no relevant")],
 [40,40,60,40,40,10,30,40,0],[55,55,50,65,50],"Phone playlist",False,False))
# 7 Claude double usage ends
c.append(C("Claude holiday promo ends 3 Jan 4pm PT: paid usage counted half; free excluded","validated","ends tomorrow",
 [40,60,60,45,40,45,45,80],"Demand: 'claude double usage' max 326. Paid users only; short-lived; Claude covered 29 Dec.",
 [N("https://lapaasvoice.com/anthropic-2x-claude-usage-as-promotion-till-jan-3/","Lapaas Voice",10,"medium",""),N("https://lumichats.com/blog/ai-price-changes-january-2027","Lumichats",4,"medium",""),YT("claude double usage","8 <14d, max 326")],
 [30,30,20,30,40,5,20,80,0],[45,40,40,55,40],"Laptop usage bar",True,False))
# 8 ChatGPT Classic retire
c.append(C("ChatGPT Classic desktop app retires 30 Jan 2027: switch to the current app, chats carry over","validated","in-app notice Nov",
 [35,55,40,40,30,35,45,65],"Demand: 'chatgpt classic app' 3 <14 d, max 54. Utility notice, low curiosity; announced Nov.",
 [N("https://www.online-tech-tips.com/openai-retiring-chatgpt-classic-app-chat-work-merge/","Online Tech Tips",59,"medium",""),N("https://mezha.ua/en/news/openai-to-retire-chatgpt-classic-316814/","Mezha",50,"medium",""),YT("chatgpt classic app","3 <14d")],
 [30,30,20,30,30,5,15,60,0],[40,40,30,60,35],"Laptop app icon swap",True,False))
# 9 Gemini Notebook make me a site
c.append(C("Gemini Notebook turns uploaded notes into an interactive study website ('make me a site'), 18+, rolling out globally","validated","Dec",
 [68,45,60,62,50,60,70,55],"Demand: 'gemini notebook website' median 32.6k, Julian Goldie 102k 2 w. Gap: covered by tutorials (6 <14 d). Facts: Digital Trends + Google blog (Notebook upgrade).",
 [N("https://digitaltrends.com/cool-tech/exam-halls-are-putting-stickers-on-shirt-buttons-because-ai-cheating-has-gone-global","Digital Trends",45,"high",""),N("https://blog.google/innovation-and-ai/technology/ai/google-ai-updates-december-2026/","Google blog",3,"high",""),YT("gemini notebook website","6 <14d, 1 >100k")],
 [55,30,25,40,40,5,20,40,0],[66,60,50,72,55],"Laptop notes -> site",True,False))
# 10 ChatGPT Apple Watch
c.append(C("ChatGPT app for Apple Watch: reply to dot messages + voice calls (Plus/Pro/Business)","validated","17 Dec",
 [60,30,55,50,45,45,55,45],"Demand: 'chatgpt apple watch' 11 <14 d, 2 >100k (OpenAI 759k). Saturated; paid only; dots covered 6 Dec.",
 [N("https://releasebot.io/updates/openai/chatgpt","Releasebot (OpenAI notes)",16,"medium",""),YT("chatgpt apple watch","11 <14d, 2 >100k")],
 [75,30,20,40,40,5,15,40,0],[55,50,40,45,45],"Watch on desk",True,True))
# 11 Read Aloud legacy voice retire
c.append(C("ChatGPT Read Aloud legacy voices retire 5 Jan 2027; new voices forced","validated","15 Dec",
 [35,50,40,40,45,35,35,60],"Demand: 'chatgpt read aloud voice' 8 <14 d, max 119. Low stakes; single source.",
 [N("https://releasebot.io/updates/openai/chatgpt","Releasebot",18,"medium",""),YT("chatgpt read aloud voice","8 <14d max 119")],
 [40,30,40,30,40,5,20,60,0],[40,40,45,40,35],"Phone speaker",False,False))
# 12 YouTube custom feeds
c.append(C("YouTube Custom Feeds: describe a 'vibe' and an AI builds a home feed","validated","announced Sep",
 [55,55,25,55,50,55,55,30],"Demand: 'youtube custom feed ai' max 488 <14 d. Old (Sep), rollout unclear, single source.",
 [N("https://gizmodo.com/youtube-will-now-let-you-customize-your-algorithm-using-ai-2000816161","Gizmodo",101,"high",""),YT("youtube custom feed ai","2 <14d")],
 [35,45,50,40,40,5,25,40,0],[58,55,50,55,55],"Phone feed",False,False))
# 13 TikTok AI content slider
c.append(C("TikTok AI content slider: see less AI in For You (Settings > Content Preferences > Manage Topics)","validated","Nov 2025",
 [60,55,20,55,55,60,55,25],"Demand: 'tiktok ai content setting' max 11k <14 d. Old (Nov 2025); single current source.",
 [N("https://www.techbuzz.ai/articles/tiktok-introduces-ai-content-control-features-for-users","TechBuzz",409,"medium",""),YT("tiktok ai content setting","2 <14d")],
 [40,50,20,35,40,5,25,30,0],[60,55,55,70,62],"Phone slider",False,True))
# 14 Spotify AI artists decline
c.append(C("Spotify's 18 biggest AI artists lost ~66% of monthly listeners June-Dec","emerging","Dec",
 [60,55,40,55,60,55,55,40],"Carried from 1 Jan cycle: single analysis, conf 47.",
 [YT("spotify ai artists","1 <14d")],[40,40,50,40,40,20,30,40,20],[62,55,60,45,55],"Vinyl + chart",False,False))
# 15 Gemini Live background
c.append(C("Gemini Live keeps working after you hang up (free, 70+ languages), builds Docs/Sheets","validated","14-15 Dec",
 [55,50,40,55,45,50,55,40],"Carried from 1 Jan cycle (58.7/67); now 18 d old.",
 [N("https://blog.google/innovation-and-ai/technology/ai/google-ai-updates-december-2026/","Google blog",3,"high","Gemini Live upgrade free 70+ languages"),N("https://www.androidcentral.com/apps-software/ai/gemini-agent-now-available","Android Central",18,"high","")],
 [45,40,25,40,45,5,25,45,0],[55,55,45,55,50],"Phone with Live orb",True,False))
# 16 Codex Cloud iPhone previews
c.append(C("Codex Cloud previews iPhone/iPad apps in the browser (Plus/Pro/Business)","emerging","29-31 Dec",
 [45,60,55,50,40,45,50,55],"Carried from 1 Jan (56.9/74); developer audience.",
 [YT("codex iphone app","from 1 Jan raw")],[30,30,25,40,45,5,20,45,0],[50,50,40,55,45],"Laptop + phone preview",False,False))
# 17 Grok trained on Claude
c.append(C("NYT: xAI engineers used Claude to train Grok; Anthropic cut access","experimental","30-31 Dec",
 [55,45,60,55,70,55,45,55],"Carried from 1 Jan (58.5/64); drama, no change for users.",
 [N("https://the-decoder.com/elon-musks-spacexsi-reportedly-trained-grok-on-claudes-answers/","The Decoder",3,"medium",""),YT("grok trained on claude","1 Jan raw")],
 [60,45,55,40,50,5,45,70,70],[65,55,70,25,45],"Two chat bubbles",False,False))
# 18 California age signals
c.append(C("California Digital Age Assurance Act live: new device setup asks your age; apps get one of 4 age ranges","validated","1 Jan",
 [50,70,60,55,55,55,50,70],"Carried from 1 Jan (59.8/70); overlaps #3 age-check angle.",
 [N("https://proton.me/blog/california-new-york-online-age-check","Proton",5,"medium",""),N("https://securityboulevard.com/2026/12/app-store-age-laws-what-changes-on-january-1-2027/","Security Boulevard",10,"medium",""),YT("california age verification apple","7 <14d max 73")],
 [30,30,25,40,40,5,25,40,0],[55,55,55,50,50],"Phone setup age wheel",True,False))
# 19 New Year AI prompts
c.append(C("New Year 2027 AI photo prompts (ChatGPT/Gemini '2026 vs 2027 future self')","experimental","New Year",
 [60,40,50,55,45,60,60,60],"Carried from 1 Jan (55.4/47): no news source; trend peaks 31 Dec-1 Jan.",
 [YT("chatgpt new year photo editing","1 Jan raw")],[60,55,30,40,45,20,20,80,0],[60,55,45,70,60],"Phone photo",False,False))
# 20 AI 2027 predictions
c.append(C("What AI changes for you in 2027 (prediction list)","experimental","New Year",
 [75,35,65,55,65,50,50,55],"Demand: 'ai backlash 2027' 17 <14 d, 5 >100k (Glenn Beck 2.0M). Saturated, speculative, no 2-source facts.",
 [N("https://siliconangle.com/2027/01/01/2027-will-be-the-year-of-the-ai-backlash/","SiliconANGLE",1,"high",""),YT("ai backlash 2027","17 <14d, 5 >100k")],
 [80,30,70,45,55,5,55,60,30],[66,55,70,45,50],"Calendar",False,False))
def S2(t,w):return S(t,w)
for t,w in [("China draft AI law (runaway models)","foreign policy"),("NY RAISE Act AI safety incident reporting 72 h","enterprise/developer rule"),("Nvidia GPU renter tracking vs China","enterprise/chips"),
 ("Five US agencies: P-256/DSA crypto vulnerable to AI","security research, not user-facing"),("Meta AI chief Alexandr Wang leaked audio","used-adjacent, celebrity drama, slur in recording (risk 90)"),("Gemini 4 code stolen","saturated (20 <14 d), changes nothing for users"),
 ("Amazon Health AI assistant hijacked by prompts","single report, health product not this audience"),("X Articles free for everyone","not AI"),("Claude desktop third-party fraud detection service","same angle as 29 Dec video (used)"),
 ("Instagram AI label rule","used 22 Dec"),("ChatGPT ads free users","used 1 Jan slot 2"),("AI job interviews","used 1 Jan slot 1"),("AI decision rights 1 Jan (CO/CA)","used 31 Dec"),("WA AI companion law","used 31 Dec"),
 ("Steam AI games","used 28 Dec"),("AI music filter Deezer/bbno$","used 30 Dec"),("PlayStation AI training","used 30 Dec"),("Gemini Agent free","used 15 Dec"),("ChatGPT sound generation","used 27 Dec"),
 ("ChatGPT GPT-Live camera","used 20 Dec"),("Google Photos Recap 2026 with Gemini captions","seasonal, ended"),("Gemini Helium model free via Auto","model release, no visible user change, 1 source"),
 ("Google Flow agent 60-second videos","Ultra only (paid $$$)"),("Google/Warby Parker/Gentle Monster Gemini glasses on sale","price not stated; Meta glasses covered 26 Dec"),("Pillowfort 2D/3D games Labs","experimental, access unclear"),
 ("Pro 200 ChatGPT usage halved","Oct, old + $200 plan not this audience"),("Gemini API price doubling 1 Jan","developer pricing"),("AI microdramas (TikTok/China)","no dated news, foreign market"),
 ("Grok 5","no release found - rumours only"),("Roblox facial age checks for chat","Jan 2026, old"),("Instagram/Meta AI training opt-out","July 2026 story, no new change"),
 ("AI voice-clone scam warnings","evergreen, no new data this week"),("CES 2027 TVs / AR glasses","event not started (next week), no facts yet"),("UK OfS: AI makes coursework 'close to impossible'","UK-only, date unclear"),
 ("ChatGPT dots follow meetings (Business/Enterprise)","enterprise")]:
  c.append(S2(t,w))
json.dump(c,open(f'/home/claude/videos-repo/engine/data/cycles/{D}/candidates.json','w'),indent=1,ensure_ascii=False)
print(len(c),sum(1 for x in c if x.get('screened')))
