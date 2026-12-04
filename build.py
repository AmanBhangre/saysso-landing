import re,sys,os
S=os.path.dirname(os.path.abspath(__file__))
src=open(f"{S}/src/page.html").read()
face="""@font-face{font-family:"Bricolage Grotesque";src:url("fonts/bricolage-grotesque-latin.woff2") format("woff2");font-weight:200 800;font-stretch:75% 100%;font-display:swap;unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:"Instrument Sans";src:url("fonts/instrument-sans-latin.woff2") format("woff2");font-weight:400 700;font-display:swap;unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}"""
pre='<link rel="preload" href="fonts/bricolage-grotesque-latin.woff2" as="font" type="font/woff2" crossorigin>\n<link rel="preload" href="fonts/instrument-sans-latin.woff2" as="font" type="font/woff2" crossorigin>'
site=src.replace("<!--FONTLINK-->",pre).replace("/*FONTFACE*/",face)
# Live waitlist (Supabase project "saysso-waitlist"). The publishable key is meant to be public:
# it can only call join_waitlist, which adds or updates a sign-up and never reads the list.
WAITLIST_ENDPOINT="https://hudhbqtodrlxwbqqkeqi.supabase.co/rest/v1/rpc/join_waitlist"
WAITLIST_KEY="sb_publishable_duyRBfdOwIfcgh0L8xYRSA_SiwpvL4s"
site=site.replace('data-waitlist-endpoint=""',f'data-waitlist-endpoint="{WAITLIST_ENDPOINT}" data-waitlist-key="{WAITLIST_KEY}"',1)

open(f"{S}/index.html","w").write(site)
gl='<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600..800&family=Instrument+Sans:wght@400..600&display=swap">'
art=src.replace("<!--FONTLINK-->",gl).replace("/*FONTFACE*/","")
art=re.sub(r"<title>.*?</title>","<title>Saysso Landing Page</title>",art)
head=re.search(r"<head>(.*?)</head>",art,re.S).group(1)
head=re.sub(r'<meta charset="utf-8">\s*<meta name="viewport"[^>]*>\s*','',head)
body=re.search(r"<body>(.*)</body>",art,re.S).group(1)
os.makedirs(f"{S}/preview",exist_ok=True)
open(f"{S}/preview/saysso-landing.html","w").write(head.strip()+"\n"+body.strip()+"\n")
print(len(site),len(head)+len(body))
