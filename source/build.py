"""build.py - turns tools.py + js/ + css/ into the finished website in dist/.
   Run:  python build.py   (inside the source folder).   Settings: config.py"""
import json,shutil,os
from config import SITE,MAIL,LINKS
DATE=__import__("datetime").date.today().isoformat();D="dist";shutil.rmtree(D,ignore_errors=True);os.makedirs(D+"/css")
shutil.copy("css/style.css",D+"/css/");shutil.copytree("js",D+"/js");os.makedirs(D+"/vendor");shutil.copy("assets/og.png",D+"/og.png")
for f in os.listdir("favicon"):
    if f not in("site.webmanifest","favicon.svg"):shutil.copy("favicon/"+f,D+"/")
json.dump({"name":"Srk Soft Tools","short_name":"Srk Tools","icons":[{"src":"/web-app-manifest-192x192.png","sizes":"192x192","type":"image/png","purpose":"any"},{"src":"/web-app-manifest-512x512.png","sizes":"512x512","type":"image/png","purpose":"any"}],"theme_color":"#12203A","background_color":"#F4F6FA","display":"standalone"},open(D+"/site.webmanifest","w"))
from tools import TOOLS, GROUPS, PRIV, ICONS, UP, DROPI
byslug={x["s"]:x for x in TOOLS}
def ext_links(): return "".join(f'<a href="{u}" rel="me noopener" target="_blank">{n}</a>' for n,u in LINKS)
FOOT=('<footer><div class="wrap"><div class="fgrid"><div><h3>Tools</h3>'+"".join(f'<a href="/{t["s"]}">{t["n"]}</a>' for t in TOOLS if not t.get("hide"))+'</div>'
 '<div><h3>Company</h3><a href="/about">About</a><a href="/contact">Contact</a><a href="/privacy">Privacy Policy</a><a href="/terms">Terms</a><a href="/disclaimer">Disclaimer</a></div>'
 '<div><h3>Srk Soft</h3>'+ext_links()+'</div></div>'
 '<p class="copy">© '+DATE[:4]+' Srk Soft. Free tools that run in your browser. Your files are never uploaded.</p></div></footer>')
def head(path,title,desc,ld):
    u=SITE+("/"+path if path else "/")
    return f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{u}"><meta name="robots" content="index,follow,max-image-preview:large"><meta property="og:type" content="website"><meta property="og:site_name" content="Srk Soft Tools"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{u}"><meta name="theme-color" content="#12203A"><meta name="color-scheme" content="light dark"><meta property="og:image" content="{SITE}/og.png"><meta name="twitter:card" content="summary_large_image"><link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="96x96" href="/favicon-96x96.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest"><link rel="stylesheet" href="/css/style.css"><script type="application/ld+json">{json.dumps(ld)}</script></head>'
def shell(path,title,desc,ld,main,tool="",extra=""):
    return head(path,title,desc,ld)+f'<body data-tool="{tool}" data-target="">'.replace(' data-target=""',"")+f'<a class="skip" href="#main">Skip to content</a><header><div class="wrap"><a class="brand" href="/"><img src="/apple-touch-icon.png" alt="" width="34" height="34">Srk Soft Tools</a><nav><a href="/">All tools</a><a href="/about">About</a><a href="/contact">Contact</a></nav></div></header><main class="wrap" id="main">{main}</main>{FOOT}{extra}</body></html>'
def lazyattr(t):
    """For a library loaded only when needed (HEIC inside the converter): tell the page script where to get it."""
    if not t.get("lazy"): return ""
    name=t["lazy"].rsplit("/",1)[1]
    if os.path.exists("vendor/"+name):
        shutil.copy("vendor/"+name,D+"/vendor/"+name); return f' data-heic="/vendor/{name}"'
    return f' data-heic="{t["lazy"]}"'
def libtag(t):
    """<script> tag for a helper library: your own copy from vendor/ (after python get_libs.py), else the public CDN."""
    if not t.get("lib"): return ""
    name=t["lib"].rsplit("/",1)[1]
    if os.path.exists("vendor/"+name):
        shutil.copy("vendor/"+name,D+"/vendor/"+name); return f'<script src="/vendor/{name}" defer></script>'
    return f'<script src="{t["lib"]}" defer></script>'
def w(name,html):open(f"{D}/{name}.html","w",encoding="utf-8").write(html)
for t in TOOLS:
    ld=[{"@context":"https://schema.org","@type":"SoftwareApplication","name":"Srk Soft "+t["n"],"url":f"{SITE}/{t['s']}","applicationCategory":"UtilitiesApplication","operatingSystem":"Any","description":t["d"],"offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"publisher":{"@type":"Organization","name":"Srk Soft","url":"https://srksoft.online"}},
        {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Tools","item":SITE+"/"},{"@type":"ListItem","position":2,"name":t["n"],"item":f"{SITE}/{t['s']}"}]}]
    rel="".join(f'<li><a href="/{r}">{byslug[r]["n"]}</a> – {byslug[r]["one"]}</li>' for r in t["rel"])
    relpills="".join(f'<a class="pill" href="/{r}">{byslug[r]["n"]}</a>' for r in t["rel"])
    xh=(f'<h2>About this tool</h2>{t["about"]}' if t.get("about") else "")+(('<h2>Tips for best results</h2><ul>'+"".join(f"<li>{x}</li>" for x in t["tips"])+'</ul>') if t.get("tips") else "")
    faq="".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in t["faq"])
    steps="".join(f"<li>{s}</li>" for s in t["steps"])
    if t["kind"]=="text": card=t["o"]      # text tools bring their own HTML
    else: card=f'<div class="drop" id="drop" tabindex="0" role="button">{UP}<b>{"Choose PDF files or drop them here" if t["acc"].startswith("application") else DROPI}</b><small>{t["hint"]}</small></div><input type="file" id="file" multiple accept="{t["acc"]}" hidden><ul class="list" id="list"></ul>{t["o"]}<div class="actions"><button class="btn" id="go" disabled>{t["btn"]}</button><button class="btn ghost" id="clear" type="button">Clear</button></div><div class="prog" id="prog" hidden><i></i></div><p id="msg" role="status" aria-live="polite"></p><ul class="list" id="out"></ul><div class="next" id="next" hidden><b>Done! What next?</b><div class="pills">{relpills}</div></div>'
    main=f'<h1>{t["h"]}</h1><p class="lead">{t["intro"]}</p><ul class="trust"><li>Free</li><li>No signup</li><li>Your files stay on your device</li></ul><section class="card" aria-label="{t["n"]} tool">{card}</section><section class="prose"><h2>How to use it</h2><ol class="steps">{steps}</ol><p class="priv">{PRIV}</p>{xh}<h2>Questions</h2>{faq}<h2>More tools</h2><ul>{rel}</ul></section>'
    ex=libtag(t)+'<script src="/js/core.js" defer></script>'+f'<script src="/js/{t["js"]}.js" defer{lazyattr(t)}></script>'   # library, shared engine, then this tool
    w(t["s"],shell(t["s"],t["t"],t["d"],ld,main,t["js"],ex))
def tool_row(t): return f'<li><a href="/{t["s"]}"><span class="ic">{ICONS[t["s"]]}</span><span class="tx"><b>{t["n"]}</b><span>{t["one"]}</span></span></a></li>'
lst="".join(f'<h2>{g}</h2><ul class="tools">'+"".join(tool_row(t) for t in TOOLS if t["g"]==g and not t.get("hide"))+'</ul>' for g in GROUPS)

POP=[("compress-image-to-50kb","Photo to 50 KB"),("jpg-to-pdf","JPG to PDF"),("passport-photo-maker","Passport photo"),("heic-to-jpg","HEIC to JPG"),("qr-code-generator","QR code")]
pops="".join(f'<a class="pill" href="/{s}">{n}</a>' for s,n in POP)
home=f'''<section class="hero"><span class="eyebrow">Free · Private · No signup</span><h1>Fix your photos and files in <em>seconds</em></h1><p class="lead">Make a photo fit a form's size limit, turn pictures into a PDF, or sharpen a dull photo. Everything runs on your own phone or computer, so your files are never uploaded.</p><div class="pills" aria-label="Popular">{pops}</div></section><div class="steps3" aria-label="How it works"><div><b>1</b>Pick a tool</div><div><b>2</b>Add your file</div><div><b>3</b>Download the result</div></div>{lst}<section class="prose"><h2>Private by design</h2><p class="priv">{PRIV} That keeps the tools fast and your documents yours.</p></section>'''
hld=[{"@context":"https://schema.org","@type":"WebSite","name":"Srk Soft Tools","url":SITE+"/"},{"@context":"https://schema.org","@type":"Organization","name":"Srk Soft","url":"https://srksoft.online","logo":SITE+"/web-app-manifest-512x512.png","sameAs":[u for _,u in LINKS]}]
w("index",shell("","Srk Soft Tools – Free Image and PDF Tools Online","Compress images to a target size, convert formats, make PDFs and merge PDFs. Free, private and processed in your browser.",hld,home))
def page(s,t,d,h,body):
    w(s,shell(s,t,d,{"@context":"https://schema.org","@type":"WebPage","name":h,"url":f"{SITE}/{s}"},f"<h1>{h}</h1><div class='prose'>{body}</div>"))
social="".join(f"<li><a href='{u}' rel='me noopener' target='_blank'>{n}</a></li>" for n,u in LINKS)
mailli=f"<li>Email: <a href='mailto:{MAIL}'>{MAIL}</a></li>" if MAIL else ""
page("about","About Srk Soft Tools","Srk Soft Tools are free image, PDF and text utilities built by Srk Soft. They run in your browser, so your files stay private.","About Srk Soft Tools",f"<p>Srk Soft builds practical software, including free open source apps in our <a href='https://apps.srksoft.online/' target='_blank' rel='noopener'>app store</a>. These web tools exist because everyday jobs, like fitting a photo into a form's size limit, should not need an account, a payment or an upload.</p><h2>How the tools work</h2><p>Every tool runs inside your browser. Your own device reads the files and makes the result. We do not receive, store or look at your files.</p><h2>What you can expect</h2><p>The tools are free, with no sign-up and no watermarks. We do not track what you process, because we never receive it. We test each tool before it is published and review the page when something changes. If a tool has a limit, such as a maximum file size, the page says so.</p><h2>Find us elsewhere</h2><ul>{social}</ul><p>Questions, or an idea for a new tool? Visit the <a href='/contact'>contact page</a>.</p>")

page("terms","Terms of Use - Srk Soft Tools","The terms for using Srk Soft Tools: lawful use, no warranty, and how your files stay in your own browser.","Terms of Use",f"<p>Last updated: {DATE}. By using Srk Soft Tools you agree to these terms.</p><h2>Use of the tools</h2><p>The tools are free to use for lawful purposes. Do not use them on content you have no right to handle.</p><h2>No warranty</h2><p>The tools are provided as they are, without any promise that results will be error free or suit a particular purpose. Check every result before you rely on it and keep your original files.</p><h2>Limit of liability</h2><p>To the extent the law allows, Srk Soft is not responsible for losses that come from using the tools.</p><h2>Your content</h2><p>You keep all rights to your files. We do not receive them.</p><h2>Changes</h2><p>We may change the tools or these terms at any time.</p>")
page("disclaimer","Disclaimer - Srk Soft Tools","Important notes on Srk Soft Tools results, including image sizes, PDFs, QR codes, calculators and the passport photo maker.","Disclaimer","<p>The tools on this site are general utilities. Results, such as an image reduced to a target size, a PDF, a QR code or a calculated age, should be checked by you before use.</p><p>The passport photo maker only resizes and arranges a picture. It does not check faces, backgrounds or official rules, and we cannot promise that any office will accept the result. Always read the requirements of the office you are applying to.</p><p>Links to other websites are provided for convenience. We are not responsible for their content.</p>")
CONTACT_URL=LINKS[0][1]     # first link in config.py LINKS (your portfolio) is where "Contact" sends people
mailp=f"<p>Email: <a href='mailto:{MAIL}'>{MAIL}</a></p>" if MAIL else ""
page("privacy","Privacy Policy - Srk Soft Tools","How Srk Soft Tools handles your files, text and data: processing stays in your browser. Includes hosting logs and advertising cookies.","Privacy Policy",f"<p>Last updated: {DATE}.</p><h2>Your files and text</h2><p>{PRIV} Text you type into tools such as the word counter also stays in your browser. We cannot see, store or share any of it.</p><h2>Information we may receive</h2><p>Our hosting provider, Cloudflare, may keep standard technical logs such as IP address, browser type and the pages requested, to keep the site secure and running. We do not ask you to create an account or give personal details.</p><h2>Cookies, advertising and third parties</h2><p>This site may show ads served by Google and its partners. Third-party vendors, including Google, use cookies to serve ads based on a user's previous visits to this and other websites. You can opt out of personalized advertising in <a href='https://adssettings.google.com' rel='noopener'>Google Ads Settings</a> or at <a href='https://www.aboutads.info' rel='noopener'>aboutads.info</a>. Some tools load a helper library from a public content delivery network, which can see your IP address when it is fetched.</p><h2>Children</h2><p>This site is general purpose and is not directed at children under 13.</p><h2>Changes</h2><p>If our practices change we will update this page and its date.</p><h2>Contact</h2><p>See the <a href='/contact'>contact page</a>.</p>")
page("contact","Contact - Srk Soft Tools","Contact Srk Soft to report a bug or suggest a new tool for Srk Soft Tools, our free browser-based file tools.","Contact",f"<p>Found a bug, or want a new tool added? We would like to hear from you.</p><p><a class='btn' href='{CONTACT_URL}' target='_blank' rel='me noopener'>Contact us on our website</a></p>{mailp}<p>You can also find us here:</p><ul>{social}</ul>")

open(D+"/404.html","w").write(shell("404","Page not found – Srk Soft Tools","Page not found.",{"@type":"WebPage"},'<h1>Page not found</h1><p class="lead"><a href="/">See all tools</a></p>').replace('content="index,follow','content="noindex,follow'))
pages=[""]+[t["s"] for t in TOOLS]+["about","privacy","terms","disclaimer","contact"]
open(D+"/sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{SITE}/{p}</loc><lastmod>{DATE}</lastmod></url>" for p in pages)+"</urlset>")
open(D+"/robots.txt","w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
CSP="default-src 'self'; script-src 'self' 'wasm-unsafe-eval' https://cdnjs.cloudflare.com https://cdn.jsdelivr.net; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self'; connect-src 'self'; worker-src 'self' blob:; object-src 'none'; base-uri 'self'; form-action 'self'; frame-ancestors 'none'"   # tighten/loosen here (AdSense later needs Google domains added)
open(D+"/_headers","w").write("/*\n  X-Content-Type-Options: nosniff\n  X-Frame-Options: DENY\n  Referrer-Policy: strict-origin-when-cross-origin\n  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), usb=()\n  Cross-Origin-Opener-Policy: same-origin\n  Content-Security-Policy: "+CSP+"\n/css/*\n  Cache-Control: public, max-age=86400\n/js/*\n  Cache-Control: public, max-age=86400\n/vendor/*\n  Cache-Control: public, max-age=31536000, immutable\n")
