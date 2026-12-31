LOGO = '''<svg viewBox="0 0 512 512" aria-hidden="true" class="mark"><rect width="512" height="512" rx="112" fill="#0B1220"/><path d="M256 84 L396 136 V252 C396 338 336 398 256 428 C176 398 116 338 116 252 V136 Z" fill="#12203A" stroke="#00A8E8" stroke-width="24" stroke-linejoin="round"/><path d="M158 258 Q256 166 354 258 Q256 350 158 258 Z" fill="none" stroke="#fff" stroke-width="20" stroke-linejoin="round"/><circle cx="256" cy="258" r="46" fill="#00A8E8"/><circle cx="256" cy="258" r="18" fill="#0B1220"/><circle cx="272" cy="242" r="7" fill="#fff"/></svg>'''
INVITE = "https://discord.com/oauth2/authorize?client_id=1580669550272192605&amp;permissions=1100317027510&amp;scope=bot+applications.commands"
EMAIL = "tuckerpeaklabs@gmail.com"
KOFI = "https://ko-fi.com/cybersentry"
COMMUNITY = "https://discord.gg/dWDdjffy63"
# Add each supporter's name here (as they want it shown), then rebuild and upload index.html.
SUPPORTERS: list[str] = []
UPDATED = "December 13, 2026"
PRIVACY_UPDATED = "December 31, 2026"

CSS = """
:root{--bg:#0B1220;--panel:#111A2E;--line:#22304D;--text:#E6ECF5;--muted:#9FB0C8;--accent:#00A8E8;--accent-ink:#04121C}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--text);font:16px/1.65 Inter,system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
a{color:var(--accent)}a:hover{color:#5CCBF5}
.wrap{max-width:1080px;margin:0 auto;padding:0 24px}
header.top{border-bottom:1px solid var(--line)}
header.top .wrap{display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap;padding-top:16px;padding-bottom:16px}
.brand{display:flex;align-items:center;gap:12px;color:var(--text);text-decoration:none;font-weight:800;font-size:20px;letter-spacing:-.01em}
.brand span b{color:var(--accent);font-weight:800}
.mark{width:40px;height:40px;flex:none}
nav{display:flex;gap:20px;flex-wrap:wrap}
nav a{color:var(--muted);text-decoration:none;font-weight:500;font-size:15px;padding:10px 0}
nav a:hover{color:var(--text)}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:48px;padding:12px 22px;border-radius:10px;font-weight:700;text-decoration:none;font-size:16px}
.btn-primary{background:var(--accent);color:var(--accent-ink)}.btn-primary:hover{background:#33BBEE;color:var(--accent-ink)}
.btn-ghost{border:1px solid var(--line);color:var(--text)}.btn-ghost:hover{border-color:var(--accent);color:var(--text)}
.hero{padding:80px 0 64px;text-align:center}
.hero .mark{width:112px;height:112px;margin:0 auto 24px;display:block}
.hero h1{font-size:clamp(36px,6vw,60px);line-height:1.08;letter-spacing:-.03em;margin:0 0 18px}
.hero h1 b{color:var(--accent)}
.hero p.lead{font-size:clamp(17px,2.2vw,20px);color:var(--muted);max-width:640px;margin:0 auto 32px}
.cta{display:flex;gap:12px;justify-content:center;flex-wrap:wrap}
section{padding:56px 0;border-top:1px solid var(--line)}
h2{font-size:clamp(26px,3.5vw,34px);letter-spacing:-.02em;margin:0 0 12px}
.sub{color:var(--muted);margin:0 0 32px;max-width:640px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}
.grid3{grid-template-columns:repeat(auto-fit,minmax(300px,1fr))}
.card{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:24px}
.card h3{margin:12px 0 6px;font-size:18px}
.card p{margin:0;color:var(--muted);font-size:15px}
.icon{width:40px;height:40px;border-radius:10px;background:#0E2A3D;display:flex;align-items:center;justify-content:center}
.icon svg{width:22px;height:22px;stroke:var(--accent);fill:none;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.tablebox{overflow-x:auto;border:1px solid var(--line);border-radius:14px}
table{width:100%;border-collapse:collapse;min-width:620px;font-size:15px}
th,td{text-align:left;padding:14px 18px;border-bottom:1px solid var(--line);vertical-align:top}
thead th{background:var(--panel);font-size:14px;text-transform:uppercase;letter-spacing:.05em;color:var(--muted)}
thead th.prem{color:#F5C451}
tbody tr:last-child td{border-bottom:0}
td:first-child{font-weight:600;white-space:nowrap}
td{color:var(--muted)}td.yes{color:var(--text)}
.price{display:flex;align-items:baseline;gap:8px;margin:24px 0 8px}
.price strong{font-size:40px;letter-spacing:-.02em}
.note{color:var(--muted);font-size:14px}
.badge{display:inline-flex;align-items:center;gap:8px;background:#0E2A3D;border:1px solid #1F4E6B;color:var(--text);border-radius:999px;padding:6px 14px;font-size:14px;font-weight:600;margin:0 0 18px}
.badge svg{width:16px;height:16px;stroke:var(--accent);fill:none;stroke-width:2.5;stroke-linecap:round;stroke-linejoin:round}
details{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:0 20px;margin-bottom:12px}
summary{cursor:pointer;font-weight:600;padding:18px 0;min-height:44px}
details p{margin:0 0 18px;color:var(--muted)}
footer{border-top:1px solid var(--line);padding:32px 0;color:var(--muted);font-size:14px}
footer .wrap{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap}
footer a{color:var(--muted)}
.legal{max-width:760px;margin:0 auto;padding:56px 24px 72px}
.legal h1{font-size:clamp(32px,5vw,44px);letter-spacing:-.02em;margin:0 0 8px}
.legal .meta{color:var(--muted);margin:0 0 32px}
.legal h2{font-size:22px;margin:40px 0 10px}
.legal p,.legal li{color:#C9D3E3}
.legal ul{padding-left:22px}
.legal li{margin-bottom:6px}
.updates section.release{padding:28px 0;border-top:1px solid var(--line)}
.updates section.release h2{margin:0 0 4px}
code{background:var(--panel);border:1px solid var(--line);border-radius:6px;padding:1px 6px;font-size:14px}
.updates .grid .card h3{margin-top:0}
.callout{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:18px 20px;margin:24px 0}
.callout p{margin:0}
.btn-gold{background:#F5C451;color:#1A1405}.btn-gold:hover{background:#FFD36E;color:#1A1405}
.wall{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 28px;padding:0;list-style:none}
.wall li{background:var(--panel);border:1px solid #5A4A1A;color:#F5C451;border-radius:999px;padding:8px 16px;font-weight:600;font-size:15px}
.wall-empty{background:var(--panel);border:1px dashed var(--line);border-radius:14px;padding:24px;color:var(--muted);margin:0 0 28px;max-width:640px}
"""

def page(title, desc, body, head=''):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#00A8E8">
<meta property="og:type" content="website">
<meta property="og:site_name" content="CyberSentry">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="https://tuckerpeaklabs.github.io/cybersentry-site/">
<meta property="og:image" content="https://tuckerpeaklabs.github.io/cybersentry-site/banner.png">
<meta property="og:image:width" content="1360">
<meta property="og:image:height" content="480">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://tuckerpeaklabs.github.io/cybersentry-site/banner.png">
<link rel="icon" href="logo.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>{CSS}</style>
{head}
</head>
<body>
<header class="top"><div class="wrap">
<a class="brand" href="index.html">{LOGO}<span>Cyber<b>Sentry</b></span></a>
<nav aria-label="Main"><a href="index.html#features">Features</a><a href="index.html#pricing">Pricing</a><a href="index.html#faq">FAQ</a><a href="index.html#community">Community</a><a href="index.html#supporters">Supporters</a><a href="updates.html">Updates</a><a href="{INVITE}">Add to Discord</a></nav>
</div></header>
<main>
{body}
</main>
<footer><div class="wrap">
<span>© 2026 CyberSentry. Not affiliated with or endorsed by Discord Inc.</span>
<span><a href="{COMMUNITY}">Community Discord</a> · <a href="{KOFI}">Ko-fi</a> · <a href="terms.html">Terms of Service</a> · <a href="privacy.html">Privacy Policy</a> · <a href="mailto:{EMAIL}">Contact</a></span>
</div></footer>
</body>
</html>
'''

def icon(d): return f'<div class="icon"><svg viewBox="0 0 24 24" aria-hidden="true">{d}</svg></div>'
SHIELD = '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>'
MEMBER_FEATURES = [
 ('<path d="M10 13a5 5 0 0 0 7.5.5l3-3a5 5 0 0 0-7-7l-1.7 1.7"/><path d="M14 11a5 5 0 0 0-7.5-.5l-3 3a5 5 0 0 0 7 7l1.7-1.7"/><path d="M4 4l16 16"/>',"Scams stopped before anyone clicks","Links to 430,000+ known scam and phishing sites, and fake look-alikes like dlscord and steamcornmunity, are removed the moment they’re posted."),
 ('<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/><path d="M12 7v4"/><path d="M12 14h.01"/>',"Scam message detection","Catches free Nitro bait, fake Steam gifts, “I accidentally reported you” and crypto scams aimed at your members."),
 ('<rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/><path d="M12 15v3"/>',"Hacked accounts quarantined, not banned","When a member’s account gets hacked and starts causing damage, CyberSentry isolates it instead of banning the real person. Their roles are saved, so one click lets them back in once they’ve secured it."),
 ('<path d="M4 4h16v12H5.17L4 17.17z"/><path d="M4 4l16 12"/>',"DM raid shield","The one-click panic lockdown also pauses DMs between members and new invites, so raiders can’t flood your members’ inboxes."),
 ('<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M8 10h3"/><path d="M8 14h8"/><path d="M15 8l2 2-2 2"/>',"Age-gated 18+ channels","<code>/agegate</code> finds adult channels that anyone can open and age-restricts them, so Discord’s own age check keeps them away from teens. No IDs collected."),
 ('<path d="M4 21V4a1 1 0 0 1 1-1h11l-2 4 2 4H5"/>',"Report Helper","When something serious happens, <code>/report-concern</code> privately walks a member through reporting it to Discord, the FBI, NCMEC or police, with a summary ready to send."),
 ('<circle cx="11" cy="11" r="8"/><path d="M21 21l-4.35-4.35"/>',"Member safety tools","Members can check a link before clicking, check a message for scams, and test whether a password has leaked."),
 ('<path d="M22 10L12 5 2 10l10 5 10-5z"/><path d="M6 12v5c3 2 9 2 12 0v-5"/>',"Security training","Quizzes, tips and a leaderboard that make spotting scams a game your members play."),
]
SERVER_FEATURES = [
 (SHIELD + '<path d="M12 8v4"/><path d="M12 16h.01"/>',"Anti-nuke protection","Stops a hacked admin or rogue bot from wiping your server: mass channel and role deletes, mass bans, webhook spam and dangerous permission changes."),
 ('<path d="M3 12a9 9 0 1 0 3-6.7L3 8"/><path d="M3 3v5h5"/>',"Undo only what changed","Daily snapshots of your roles, channels and permissions. After an attack, CyberSentry shows exactly what was changed or deleted and puts back only that, leaving everything else alone."),
 ('<path d="M10.3 3.9L1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"/><path d="M12 9v4"/><path d="M12 17h.01"/>',"One-click panic lockdown","A big red button for your staff. One click pauses chat in every channel, new invites and member DMs. Unlock puts everything back exactly as it was."),
 (SHIELD + '<path d="M8 12h8"/>',"Server Shield: takedown protection","Keeps someone else&rsquo;s upload from getting your server deleted. <code>/servershield medialock on</code> makes new accounts earn file uploads, <code>/servershield audit</code> checks your 18+ labels, and <b>Remove illegal content</b> deletes, bans and logs only IDs and times."),
 ('<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',"Raid defense","Spots join floods and mass-ping spam. Premium locks down and times out raiders automatically."),
 ('<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/><path d="M9 15l6-6"/><path d="M9 9l6 6"/>',"Malware file blocking","Removes files that can install programs, including disguised ones like invoice.pdf.exe."),
 ('<path d="M10 13a5 5 0 0 0 7.5.5l3-3a5 5 0 0 0-7-7l-1.7 1.7"/><path d="M14 11a5 5 0 0 0-7.5-.5l-3 3a5 5 0 0 0 7 7l1.7-1.7"/>',"Invite link filter","Stops server ads: Discord invite links to other servers are removed and logged, and repeat posters get a short timeout. Allow promo channels, trusted roles and partner servers with <code>/invitefilter allow</code>."),
 (SHIELD + '<path d="M9 12l2 2 4-4"/>',"Security audit","Scores your server’s settings and tells you exactly what to fix, in plain English. Plus a daily threat news digest from CISA."),
]
def cards(items): return "".join(f'<div class="card">{icon(d)}<h3>{t}</h3><p>{p}</p></div>' for d,t,p in items)
member_features, server_features = cards(MEMBER_FEATURES), cards(SERVER_FEATURES)
ROWS = [
 ("Scam &amp; phishing links","Blocks 430,000+ known scam sites and look-alikes","+ Malware link intelligence (abuse.ch)"),
 ("Scam messages","Nitro, Steam, crypto and fake-report scams","—"),
 ("Takedown protection (Server Shield)","New-account media lock, 18+ label audit, illegal content removal","—"),
 ("Hacked accounts","<code>/quarantine</code> with one-click Release, Kick or Ban","Attackers quarantined automatically"),
 ("Dangerous files","Blocks executables and disguised files","+ Known-malware fingerprint check"),
 ("Raids","Join-flood alerts, one-click panic lockdown (pauses chat, invites and member DMs)","Automatic lockdown and raider timeouts"),
 ("Anti-nuke","Alerts on mass deletes, mass bans, webhook spam and dangerous permission changes","Stops the attacker your way (quarantine, instant ban, or quarantine then auto-ban), plus daily snapshots that undo only what changed"),
 ("New members","—","New-account gate and Verify button"),
 ("Security audit","Score + top 3 fixes","Full audit, every fix"),
 ("Member tools","Link check, scam check, password leak check, CVE lookup","+ Email breach lookup, file check"),
 ("Threat news","Daily digest","Hourly alerts filtered to your vendors"),
 ("Training","Tips, quizzes, leaderboard","+ Spot-the-Scam drills, daily auto-tips"),
 ("Incident history","Last 5","Last 25"),
]
rows = "".join(f'<tr><td>{a}</td><td class="yes">{b}</td><td class="yes">{c}</td></tr>' for a,b,c in ROWS)
FAQ = [
 ("Is CyberSentry verified by Discord?","Yes. CyberSentry is a verified Discord app, owned by Tucker Peak Labs. Verification means Discord has confirmed the developer&rsquo;s identity and the app meets its Developer Policy."),
 ("Is it really free?","Yes. All core protection is free forever: scam links, scam messages, dangerous files, raid alerts, anti-nuke alerts and member tools. Premium adds automation and deeper checks."),
 ("Does CyberSentry read our messages?","It checks each message for scam links, scam wording and risky files the moment it’s posted. Messages aren’t saved. Only details of something it removes are logged, so your moderators can review it. See the <a href=\"privacy.html\">Privacy Policy</a>."),
 ("Will it catch every scam?","No tool can promise that, and we don’t. CyberSentry blocks a huge share of common scams and gets updated lists every hour, but members should still be careful."),
 ("How do I pay for Premium?","Inside Discord. Open the bot’s profile or run /premium and press Upgrade. Discord handles billing, renewals and cancellations."),
 ("What does “protects your members too” mean?","Most security bots only guard the server: channels, roles and settings. CyberSentry also looks after the people in it. It removes scams before members click, catches scam DMs’ favourite tricks, gives members tools to check links and passwords, and when a member’s account gets hacked it quarantines the account instead of banning the real person, so they can get back in once it’s secure."),
 ("What is anti-nuke protection?","A “nuke” is when a hacked admin account or a rogue bot deletes your channels and roles or bans your members in seconds. CyberSentry watches your server’s audit log and alerts you and the server owner the moment someone goes over the limit. With Premium it also stops the attacker the way you choose: quarantine them so your staff can decide, ban them instantly, or quarantine them and ban automatically if nobody releases them in time (pick it with <code>/antinuke settings</code>). Rogue bots are kicked or banned. and <code>/antinuke restore</code> shows exactly what was changed or deleted since the last good snapshot and puts back only that. Run <code>/antinuke setup</code> to turn it on."),
 ("What is the panic button?","Run <code>/panic</code> in a staff channel to post a one-click Emergency Lockdown button. It pauses chat in every channel, new invites and DMs between members. Nothing is deleted, and Unlock puts every channel back exactly as it was."),
 ("What permissions does it need?","Manage Messages (remove scams), Moderate Members (timeouts), Kick Members (new-account gate), Manage Channels (lockdown), Manage Roles (verification and anti-nuke), Manage Server (raid auto-defense and pausing invites and DMs during a lockdown), and View Audit Log, Ban Members and Manage Webhooks (anti-nuke)."),
 ("Who are server managers, and are they filtered?","Anyone with the Manage Server permission is trusted and not filtered. Everyone else is."),
]
faq = "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in FAQ)

ic_idea = icon('<path d="M9 18h6M10 22h4M12 2a7 7 0 0 0-4 12.7V17h8v-2.3A7 7 0 0 0 12 2z"/>')
ic_help = icon('<circle cx="12" cy="12" r="10"/><path d="M9.1 9a3 3 0 0 1 5.8 1c0 2-3 3-3 3M12 17h.01"/>')
ic_bug = icon('<rect x="8" y="6" width="8" height="14" rx="4"/><path d="M19 7l-3 2M5 7l3 2M19 19l-3-2M5 19l3-2M20 13h-4M4 13h4M10 4l1 2M14 4l-1 2"/>')
ic_news = icon('<path d="M4 4h13v16H6a2 2 0 0 1-2-2zM17 8h3v10a2 2 0 0 1-2 2M8 8h5M8 12h5M8 16h3"/>')
from html import escape
wall = ('<ul class="wall">' + "".join(f"<li>{escape(n)}</li>" for n in SUPPORTERS) + "</ul>") if SUPPORTERS \
    else '<p class="wall-empty">No names here yet. Be the first on the wall!</p>'

INDEX_HEAD = '<link rel="canonical" href="https://tuckerpeaklabs.github.io/cybersentry-site/">\n<script type="application/ld+json">{"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "CyberSentry", "applicationCategory": "SecurityApplication", "operatingSystem": "Discord", "url": "https://tuckerpeaklabs.github.io/cybersentry-site/", "description": "Free Discord security bot that protects your server and your members: anti-nuke, anti-raid and anti-scam protection, hacked-account quarantine and one-click panic lockdown.", "featureList": ["Anti-nuke protection", "Snapshot restore of only what changed", "Hacked-account quarantine", "One-click panic lockdown", "Server takedown protection", "Anti-raid protection", "Scam and phishing link blocking", "Malware file blocking", "Security audit"], "offers": [{"@type": "Offer", "price": "0", "priceCurrency": "USD", "name": "Free"}, {"@type": "Offer", "price": "4.99", "priceCurrency": "USD", "name": "Premium (per server, per month)"}], "publisher": {"@type": "Organization", "name": "Tucker Peak Labs"}}</script>'
index = page("CyberSentry: the Discord security bot that protects your members too",
 "Free Discord security bot that protects your server and your members: anti-nuke, anti-raid and anti-scam protection, hacked-account quarantine and one-click panic lockdown.", f'''
<div class="hero"><div class="wrap">
{LOGO}
<div class="badge"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6L9 17l-5-5"/></svg>Verified Discord app</div>
<h1>The security bot that protects your <b>members</b> too.</h1>
<p class="lead">Most security bots guard your server. CyberSentry also looks after the people in it: it stops scams before anyone clicks, quarantines hacked accounts instead of banning the real person, and shields members from DM raids. Plus anti-nuke, anti-raid and malware blocking, free.</p>
<div class="cta"><a class="btn btn-primary" href="{INVITE}">Add to Discord: it&rsquo;s free</a><a class="btn btn-ghost" href="{COMMUNITY}">Join the community</a></div>
</div></div>
<section id="features"><div class="wrap">
<h2>Protects your members</h2>
<p class="sub">The people in your server are who scammers are really after. CyberSentry watches out for them.</p>
<div class="grid grid3">{member_features}</div>
</div></section>
<section id="server"><div class="wrap">
<h2>Protects your server</h2>
<p class="sub">Stops attacks fast, and when something does go wrong, puts back exactly what changed.</p>
<div class="grid grid3">{server_features}</div>
</div></section>
<section id="pricing"><div class="wrap">
<h2>Free vs Premium</h2>
<p class="sub">Free covers the essentials for every server. Premium adds automation and deeper checks for communities that want more.</p>
<div class="tablebox"><table>
<thead><tr><th scope="col">Feature</th><th scope="col">Free</th><th scope="col" class="prem">Premium</th></tr></thead>
<tbody>{rows}</tbody></table></div>
<div class="price"><strong>$4.99</strong><span class="note">per server, per month. Billed through Discord. Cancel anytime.</span></div>
<div class="cta" style="justify-content:flex-start;align-items:center;margin-top:24px"><a class="btn btn-primary" href="{INVITE}">Add CyberSentry free</a><span class="badge" style="margin:0"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6L9 17l-5-5"/></svg>Verified Discord app &middot; No Administrator permission needed</span></div>
</div></section>
<section id="faq"><div class="wrap">
<h2>Questions</h2>
<div style="max-width:760px">{faq}</div>
<div class="callout" style="max-width:760px;display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap"><p><strong>Ready?</strong> Setup takes about a minute.</p><a class="btn btn-primary" href="{INVITE}">Add to Discord</a></div>
</div></section>
<section id="community"><div class="wrap">
<h2>Join the CyberSentry Community</h2>
<p class="sub">Our Discord server is where CyberSentry gets built, together with the people who use it.</p>
<div class="grid">
<div class="card">{ic_idea}<h3>Shape what&rsquo;s next</h3><p>Post ideas in the suggestions forum and vote on others. Staff tag every idea with its status, so you can see what&rsquo;s planned.</p></div>
<div class="card">{ic_help}<h3>Get help fast</h3><p>Ask setup questions in the help forum, check the FAQ, or try every command in the bot playground.</p></div>
<div class="card">{ic_bug}<h3>Report bugs</h3><p>Found something off? The bug-reports forum goes straight to the developer.</p></div>
<div class="card">{ic_news}<h3>Stay ahead of threats</h3><p>Daily threat news and security tips, plus announcements and the changelog for every update.</p></div>
</div>
<div class="cta" style="justify-content:flex-start;margin-top:28px"><a class="btn btn-primary" href="{COMMUNITY}">Join the community on Discord</a></div>
</div></section>
<section id="supporters"><div class="wrap">
<h2>Supporters</h2>
<p class="sub">CyberSentry is built by one person and kept free for every server. These people help pay for hosting and new features. Thank you!</p>
{wall}
<div class="cta" style="justify-content:flex-start"><a class="btn btn-gold" href="{KOFI}">&#9749; Tip on Ko-fi</a></div>
<p class="note" style="margin-top:14px">Tips are a thank-you and don&rsquo;t include Premium, which is only sold through Discord. Supporters get the gold Supporter role and the private lounge in the CyberSentry Community Discord.</p>
</div></section>''', head=INDEX_HEAD)

terms = page("Terms of Service | CyberSentry","CyberSentry Terms of Service", f'''
<article class="legal">
<h1>Terms of Service</h1>
<p class="meta">Last updated: {UPDATED}</p>
<p>These Terms govern your use of CyberSentry (the &ldquo;Bot,&rdquo; the &ldquo;Service&rdquo;), a Discord application operated by Mitch Bascom, Mississippi, USA (&ldquo;we,&rdquo; &ldquo;us&rdquo;). By adding the Bot to a server or using its commands, you agree to these Terms. If you don&rsquo;t agree, don&rsquo;t use the Service.</p>

<h2>1. Who can use it</h2>
<p>You must follow <a href="https://discord.com/terms">Discord&rsquo;s Terms of Service</a> and <a href="https://discord.com/guidelines">Community Guidelines</a>, including Discord&rsquo;s minimum age for your country. If you add the Bot to a server, you confirm you have permission to do so and you accept these Terms for that server.</p>

<h2>2. What the Service does</h2>
<p>CyberSentry helps reduce scams, phishing, malware and raids in Discord servers. It provides automatic moderation, security tools, threat news and training. Features may be added, changed or removed at any time.</p>

<div class="callout"><p><strong>No guarantee of security.</strong> CyberSentry reduces risk but cannot detect or stop every scam, malicious link, file or attack. It may also flag or remove legitimate content by mistake. You remain responsible for your server, your accounts and your own safety online. CyberSentry is not a replacement for good security practices, antivirus software, or professional security advice.</p></div>

<h2>3. Acceptable use</h2>
<p>You agree not to:</p>
<ul>
<li>use the Service to harass, stalk, dox or harm anyone;</li>
<li>look up email addresses with /breach that aren&rsquo;t yours, unless you have the owner&rsquo;s permission;</li>
<li>try to overload, disrupt, reverse-engineer or get around the Service&rsquo;s limits or premium checks;</li>
<li>use the Service to test, plan or carry out attacks, or to develop scams or malware;</li>
<li>break any law or Discord policy while using the Service.</li>
</ul>
<p>We may limit, suspend or remove access for anyone who breaks these rules.</p>

<h2>4. Premium subscriptions</h2>
<ul>
<li>Premium is a per-server subscription sold and billed by Discord through its in-app purchase system. Discord&rsquo;s own terms for paid services apply to every purchase.</li>
<li>Subscriptions renew automatically until canceled. Cancel any time in Discord; Premium stays active until the end of the paid period.</li>
<li>Refunds are handled by Discord under Discord&rsquo;s refund policy.</li>
<li>Prices and Premium features may change. We&rsquo;ll give notice of price changes before they take effect on your next renewal.</li>
<li>If the Service is permanently shut down, we will stop new renewals.</li>
</ul>

<h2>5. Third-party services</h2>
<p>The Service uses outside data sources, including Discord, community scam-domain lists, abuse.ch ThreatFox, XposedOrNot, Have I Been Pwned&rsquo;s Pwned Passwords, the U.S. Cybersecurity and Infrastructure Security Agency (CISA), and the National Vulnerability Database (NVD). We don&rsquo;t control these services and aren&rsquo;t responsible for their accuracy or availability. This product uses the NVD API but is not endorsed or certified by the NVD.</p>

<h2>6. Availability</h2>
<p>We try to keep the Service running, but it&rsquo;s provided without any uptime promise. It may be interrupted for maintenance, outages, or reasons outside our control.</p>

<h2>7. Ending use</h2>
<p>You can stop using the Service at any time by removing the Bot from your server. We may stop offering the Service, or end your access, at any time.</p>

<h2>8. Disclaimer of warranties</h2>
<p>THE SERVICE IS PROVIDED &ldquo;AS IS&rdquo; AND &ldquo;AS AVAILABLE,&rdquo; WITHOUT WARRANTIES OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, ACCURACY AND NON-INFRINGEMENT, TO THE FULLEST EXTENT ALLOWED BY LAW.</p>

<h2>9. Limitation of liability</h2>
<p>TO THE FULLEST EXTENT ALLOWED BY LAW, WE ARE NOT LIABLE FOR ANY INDIRECT, INCIDENTAL, SPECIAL, CONSEQUENTIAL OR PUNITIVE DAMAGES, OR FOR LOST DATA, ACCOUNTS, PROFITS OR GOODWILL, INCLUDING LOSSES FROM SCAMS, HACKS OR CONTENT THE SERVICE DID OR DID NOT REMOVE. OUR TOTAL LIABILITY FOR ANY CLAIM IS LIMITED TO THE GREATER OF THE AMOUNT PAID FOR PREMIUM FOR THE AFFECTED SERVER IN THE 12 MONTHS BEFORE THE CLAIM, OR US $50.</p>

<h2>10. Indemnity</h2>
<p>You agree to cover us against claims arising from your misuse of the Service or your breach of these Terms.</p>

<h2>11. Governing law</h2>
<p>These Terms are governed by the laws of the State of Mississippi, USA, without regard to conflict-of-law rules. Any dispute will be handled in the state or federal courts located in Mississippi, unless the law where you live requires otherwise.</p>

<h2>12. Changes</h2>
<p>We may update these Terms. We&rsquo;ll change the date above and, for important changes, post a notice in the Bot&rsquo;s support channels. Continuing to use the Service means you accept the updated Terms.</p>

<h2>13. Contact</h2>
<p>Questions? Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</article>''')

privacy = page("Privacy Policy | CyberSentry","CyberSentry Privacy Policy", f'''
<article class="legal">
<h1>Privacy Policy</h1>
<p class="meta">Last updated: {PRIVACY_UPDATED}</p>
<p>This policy explains what CyberSentry (the &ldquo;Bot&rdquo;), operated by Mitch Bascom, Mississippi, USA (&ldquo;we,&rdquo; &ldquo;us&rdquo;), collects, why, and how you can delete it.</p>

<div class="callout"><p><strong>Short version:</strong> We store server settings, security incident logs (deleted after 90 days; Teen Shield records after 30 days) and quiz points. We do not store your messages, passwords, the emails you check, or your files. We never sell data. Removing the Bot deletes that server&rsquo;s data.</p></div>

<h2>1. What we store</h2>
<ul>
<li><strong>Server settings:</strong> the server&rsquo;s ID and the options its admins choose, such as log channel, protection switches and keyword filters.</li>
<li><strong>Security incident logs:</strong> when the Bot removes or flags something, it saves the server ID, the user ID of the person who posted it, the type of incident, the time, and a short description (for example, the channel, the blocked link or file name, and why it was flagged). Logs are kept for <strong>90 days</strong>, then deleted automatically.</li>
<li><strong>Teen Shield and Safety Scan records:</strong> when Teen Shield flags a possible lure, shared contact info, a sextortion threat, a hit-and-run account, self-harm language or a member asking for help, it saves the server ID, the member&rsquo;s user ID, a link to the message, the reason and the time. <strong>Message text is not saved.</strong> These records are deleted after <strong>30 days</strong>.</li>
<li><strong>Member reports (&ldquo;Report to mods&rdquo;):</strong> when a member reports a message, a copy of its text (up to 1,000 characters) and the reporter&rsquo;s optional reason are posted in the server&rsquo;s private moderator log channel, so the evidence isn&rsquo;t lost if the message is deleted. Images and files are never copied. That alert is a Discord message controlled by the server&rsquo;s moderators. The Bot&rsquo;s own database saves only the message link, the reporter&rsquo;s user ID and the time (deleted after 30 days). The reported person isn&rsquo;t told who reported them.</li>
<li><strong>Moderator reports (/report age-concern):</strong> the moderator&rsquo;s short note and the member&rsquo;s user ID, kept in the incident log for 90 days. CyberSentry never asks for or stores anyone&rsquo;s age, ID or face scan.</li>
<li><strong>Illegal content removals:</strong> when a moderator uses &ldquo;Remove illegal content,&rdquo; the Bot saves only the message, channel, poster and moderator IDs and the times it was posted and removed, for the server&rsquo;s records and any appeal (90 days). The Bot never opens, copies, saves or forwards the content itself.</li>
<li><strong>Server Shield settings:</strong> whether the media lock is on, the &ldquo;Trusted Poster&rdquo; role&rsquo;s ID, and the @everyone file and link-preview permissions from before the lock, so they can be restored.</li>
<li><strong>Quiz points:</strong> your user ID, server ID and points, for the leaderboard.</li>
<li><strong>Lockdown records:</strong> which channels were locked, so /unlock can restore them.</li>
<li><strong>Feedback (/feedback):</strong> what you write, your Discord username and user ID, and the server&rsquo;s name and ID are posted to a private staff channel in our Discord community server so we can read it and reply. The Bot&rsquo;s database doesn&rsquo;t store it. To have a message removed, email us.</li>
<li><strong>Anti-nuke data:</strong> a list of people and bots a server trusts and, for Premium servers, a snapshot of the server&rsquo;s channel and role layout (names, settings and permissions, including user IDs in channel permissions) so deleted channels and roles can be rebuilt. No messages are included.</li>
</ul>

<h2>2. What we process but don&rsquo;t store</h2>
<ul>
<li><strong>Messages:</strong> the Bot reads new and edited messages in servers it&rsquo;s in to check for scam links, scam wording, mass mentions and risky files. Message text is checked in memory and not saved, except the short incident description above when something is flagged.</li>
<li><strong>Passwords (/password):</strong> your password is scrambled (SHA-1 hashed) on our server. Only the first 5 characters of that hash are sent to Have I Been Pwned&rsquo;s Pwned Passwords service. Your password is never saved or logged.</li>
<li><strong>Email addresses (/breach):</strong> the email you enter is sent to XposedOrNot to check for breaches. The result is kept in memory for up to 24 hours to avoid repeat lookups, then discarded. It is never written to our database.</li>
<li><strong>Files (/scanfile and Premium file scans):</strong> the file is downloaded into memory to calculate its fingerprint (hash), then discarded. Only the fingerprint is checked, locally and with abuse.ch ThreatFox. Files are not uploaded anywhere.</li>
<li><strong>Links (/scanurl and Premium link scans):</strong> links may be checked against our local lists and sent to abuse.ch ThreatFox.</li>
<li><strong>Member joins and leaves:</strong> join times, leave times and account creation dates are used in memory to detect raids, brand-new accounts and hit-and-run accounts.</li>
<li><strong>Teen Shield and Game Scam Shield checks:</strong> messages are checked in memory for lure wording, contact info, threats and requests for passwords or login codes. Nothing is saved unless something is flagged, and then only the record described above.</li>
<li><strong>Evidence packets (&ldquo;Save evidence&rdquo;):</strong> user and message IDs, links, times and the message text are shown only to the moderator who asks. The packet isn&rsquo;t saved.</li>
<li><strong>Help messages:</strong> if someone writes about suicide or self-harm, the Bot may send them a private message with crisis resources (such as 988). The Bot doesn&rsquo;t save what they wrote. The &ldquo;I need help&rdquo; panel stores nothing unless the member chooses &ldquo;Let a mod know,&rdquo; and then only their user ID is shared with moderators.</li>
</ul>

<h2>3. Payments</h2>
<p>Premium is purchased through Discord. Discord processes all payment information. We only receive whether a server has an active subscription. We never see card or billing details.</p>

<h2>4. Who we share data with</h2>
<p>We do not sell or rent personal data, and we don&rsquo;t use it for advertising. Data is shared only as needed to run the Service:</p>
<ul>
<li><strong>Discord</strong>, which the Bot runs on (<a href="https://discord.com/privacy">Discord Privacy Policy</a>);</li>
<li>our <strong>hosting provider</strong>, which stores the database and short-lived operational logs (for example, server names and IDs when the Bot joins or leaves);</li>
<li><strong>Have I Been Pwned</strong> (password hash prefix), <strong>XposedOrNot</strong> (emails you check), and <strong>abuse.ch ThreatFox</strong> (links and file fingerprints), only when the related feature is used;</li>
<li>authorities, if required by law.</li>
</ul>
<p>Server moderators can see incident logs, alerts (including member report copies) and quiz leaderboards for their own server. Moderators may choose to report something to Discord, NCMEC&rsquo;s CyberTipline or police; those reports are made by the moderators, not by CyberSentry.</p>

<h2>5. How long we keep it</h2>
<ul>
<li>Incident logs: 90 days.</li>
<li>Teen Shield, Safety Scan and member-report records: 30 days.</li>
<li>Server settings and quiz points: until the Bot is removed from the server, or you delete them.</li>
<li>When the Bot is removed from a server, all of that server&rsquo;s stored data is deleted.</li>
</ul>

<h2>6. Your choices</h2>
<ul>
<li>Run <strong>/deletemydata</strong> to erase your quiz points everywhere.</li>
<li>Run <strong>/privacy</strong> for a quick summary inside Discord.</li>
<li>Server admins can remove the Bot to delete all of the server&rsquo;s data.</li>
<li>To request a copy of your data, or deletion of incident logs about you, email <a href="mailto:{EMAIL}">{EMAIL}</a> with your Discord user ID. We&rsquo;ll respond within 30 days. Depending on where you live (for example California or the EU/UK), you may have additional rights to access, correct or delete your data. Contact us to use them.</li>
</ul>

<h2>7. Security</h2>
<p>We use reasonable measures to protect stored data, including restricted access to the database and secret credentials. No system is perfectly secure.</p>

<h2>8. Children</h2>
<p>The Service follows Discord&rsquo;s age requirements and is not directed at children under 13. We don&rsquo;t knowingly collect data from children under 13. If you believe we have, contact us and we&rsquo;ll delete it.</p>
<p>Teen Shield is built to help protect teens (13&ndash;17) on Discord. It keeps as little as possible: no message text in its records, no images, no ages, IDs or face scans, and its records are deleted after 30 days. Age checks are handled by Discord, never by CyberSentry.</p>

<h2>9. Changes</h2>
<p>We&rsquo;ll update the date above when this policy changes and post a notice for important changes.</p>

<h2>10. Contact</h2>
<p>Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</article>''')


# ---------------------------------------------------------------- updates page
# Newest first. Add a release here on release day, then rebuild and upload updates.html.
RELEASES = [
    ("1.5.1", "December 31, 2026", "Server Shield", [
        ("Verified by Discord", "CyberSentry is now a verified Discord app. Look for the checkmark next to its name."),
        ("Media lock (free)", "<code>/servershield medialock on</code>: brand-new members can chat and post links, but can&rsquo;t upload files or images until they&rsquo;ve been in the server a few days. They get a Trusted Poster role automatically, and staff get it right away."),
        ("18+ label audit (free)", "<code>/servershield audit</code> finds channels that look 18+ but aren&rsquo;t age-restricted, 18+ channels your teen role can see, and risky settings. One click fixes most of it."),
        ("Remove illegal content (free)", "Right-click a message &rarr; Apps &rarr; <b>Remove illegal content</b>. Report it to Discord first, then CyberSentry deletes it, bans the poster and logs only IDs and times for any appeal. Nothing from the message is copied or saved. <code>/servershield playbook</code> has the steps."),
        ("Changed", "<code>/report underage</code> is now <code>/report age-concern</code>. It works the same way."),
    ]),
    ("1.4.1", "December 25, 2026", "Invite link filter", [
        ("Invite link filter (free)", "Turn it on with <code>/invitefilter on</code> to stop server ads. Discord invite links to other servers are removed and logged, and anyone who keeps posting them gets a 10-minute timeout. Staff, invites to your own server and anything you allow are never blocked."),
        ("Allow lists", "<code>/invitefilter allow channel</code> for promo channels, <code>/invitefilter allow role</code> for trusted members, and <code>/invitefilter allow server</code> for partner servers. <code>/invitefilter status</code> shows your settings."),
        ("Fixed", "The scam link list is back to full strength (430,000+ known scam sites) after one of its sources moved."),
    ]),
    ("1.4", "December 16, 2026", "Family Safety", [
        ("Age gate (free)", "<code>/agegate scan</code> finds channels that look 18+ but aren&rsquo;t age-restricted. <code>/agegate setup</code> marks the ones you pick (or all of them with one button), so Discord&rsquo;s own age check keeps them away from accounts it hasn&rsquo;t confirmed as adults. CyberSentry never collects IDs."),
        ("Underage report (free)", "<code>/report underage</code> lets members privately flag someone who may be under Discord&rsquo;s minimum age. Only your moderators see it."),
        ("Report Helper (free)", "<code>/report-concern</code> walks anyone through reporting grooming, threats, sextortion or exploitation, then gives them a private summary and the right places to send it: Discord, the FBI, NCMEC&rsquo;s CyberTipline or local police."),
        ("Feedback", "<code>/feedback</code> sends ideas and bug reports straight to the CyberSentry team from any server."),
    ]),
    ("1.3", "December 13, 2026", "Anti-nuke, quarantine and panic lockdown", [
        ("Anti-nuke (free)", "Watches for a rogue admin or hacked account wrecking a server: mass channel or role deletes, mass bans and kicks, webhook spam, dangerous permission changes, and bots added with Administrator. Alerts your log channel and DMs the server owner."),
        ("Quarantine instead of instant bans", "A hacked or rogue account is isolated, not banned: its roles are saved and removed, it can’t see or post in channels, and your staff decide with one click: Release (everything back), Kick or Ban. Premium does it automatically when anti-nuke triggers; <code>/quarantine</code> and <code>/release</code> work on every server."),
        ("Your choice of response (Premium)", "Owners pick how anti-nuke stops an attacker with <code>/antinuke settings response:</code>: Quarantine (staff decide), Instant ban, or Combination (quarantine, then ban automatically if nobody presses Release within the hours you choose)."),
        ("Undo only what changed (Premium)", "Daily snapshots of roles, channels and permissions. <code>/antinuke restore</code> shows exactly what was deleted or changed, then rebuilds and reverts only that. The last good snapshot is kept safe for 24 hours after an attack."),
        ("One-click panic lockdown", "Run <code>/panic</code> to post an Emergency Lockdown button for your staff. One click pauses chat everywhere, new invites and DMs between members; Unlock puts it all back."),
        ("Trusted list", "Mark co-owners and bots you trust with <code>/antinuke trust</code> so they never trigger alerts."),
        ("Update notes", "Choose where CyberSentry posts its release notes with <code>/setup updates</code>, or turn them off."),
        ("Security audit", "<code>/securityaudit</code> now checks anti-nuke and the permissions it needs."),
    ]),
]
EARLIER = ("Before 1.3", "Scam and phishing link blocking (430,000+ known scam sites plus look-alike detection), scam message detection, dangerous file blocking, mass-ping and raid protection, <code>/lockdown</code>, the security audit, threat news, and security tools like <code>/scanurl</code> and <code>/password</code>.")
COMING = [
    ("Teen Shield", "Extra protection for teen-focused communities, plus Game Scam Shield to block free Robux, V-Bucks and fake mod scams. Planned for early 2027."),
    ("Spam control", "Message flood protection and a custom word filter. Planned."),
    ("Web dashboard", "Manage CyberSentry settings from your browser. Planned."),
]


def release_html(v, date, headline, items):
    vid = v.replace(".", "-")
    lis = "".join(f"<li><strong>{t}:</strong> {d}</li>" for t, d in items)
    return (f'<section class="release" id="v{vid}" aria-labelledby="h{vid}">'
            f'<h2 id="h{vid}">Version {v}: {headline}</h2><p class="meta">{date}</p><ul>{lis}</ul></section>')


_coming = "".join(f'<div class="card"><h3>{t}</h3><p>{d}</p></div>' for t, d in COMING)
_releases = "".join(release_html(*r) for r in RELEASES)
_body = (
    '<article class="legal updates">'
    '<h1>Updates</h1>'
    f'<p class="meta">What&rsquo;s new in CyberSentry, newest first. Release notes also post in the '
    f'<a href="{COMMUNITY}">CyberSentry Community</a> Discord.</p>'
    f'{_releases}'
    f'<section class="release" aria-labelledby="hearlier"><h2 id="hearlier">{EARLIER[0]}</h2><p>{EARLIER[1]}</p></section>'
    '<h2>Coming next</h2>'
    '<p class="meta">Plans can change. Dates aren&rsquo;t promises.</p>'
    f'<div class="grid">{_coming}</div>'
    f'<p style="margin-top:32px"><a class="btn btn-primary" href="{INVITE}">Add CyberSentry to Discord</a></p>'
    '</article>'
)
updates = page("CyberSentry updates and changelog: the Discord security bot that protects your members too",
               "What's new in CyberSentry, the free Discord security bot: release notes for anti-nuke, "
               "scam protection and safety features, plus what's coming next.", _body)
open("updates.html", "w").write(updates)

open("index.html","w").write(index);
open("robots.txt","w").write("User-agent: *\nAllow: /\nSitemap: https://tuckerpeaklabs.github.io/cybersentry-site/sitemap.xml\n")
open("sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
  + "".join(f"<url><loc>https://tuckerpeaklabs.github.io/cybersentry-site/{u}</loc></url>" for u in ("", "updates.html", "terms.html", "privacy.html"))
  + "</urlset>\n")
open("terms.html","w").write(terms); open("privacy.html","w").write(privacy)
open("logo.svg","w").write(open("/home/claude/logo/cybersentry-logo.svg").read())
print(len(index),len(terms),len(privacy))
