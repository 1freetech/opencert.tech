"""Cross-reference BitcoinVersus.tech lessons against OpenCert and build WXR import files for the missing ones.

Runs in GitHub Actions (public WordPress.com REST API, no credentials).
Outputs migration/<date>/: report.json, missing.csv, opencert-missing-lessons-partNN.xml
"""
import csv, datetime, hashlib, html, json, pathlib, re, sys, time, urllib.parse, urllib.request

API = "https://public-api.wordpress.com/wp/v2/sites/{site}/{kind}"
UA = "OpenCert lesson sync/1.0 (+https://github.com/1freetech/opencert.tech)"
BV, OC = "bitcoinversus.tech", "opencert.wordpress.com"
STAMP = datetime.date.today().isoformat()
OUT = pathlib.Path(__file__).resolve().parents[1] / "migration" / STAMP
OUT.mkdir(parents=True, exist_ok=True)
MAX_BYTES = 18_000_000

# BitcoinVersus.tech categories that hold lessons / technical documentation.
LESSON_CATS = {
    2509703: "Tech Docs", 34922710: "Linux+", 346871: "CompTIA Network+", 793675377: "Technical Explainers",
    792709720: "Printed Circuit Boards", 547916683: "Electrical · Technician", 792778074: "Hashboard Repair Engineering",
    792614178: "History of Engineering", 792614177: "History of Materials Science", 33950611: "Electrical · Engineer",
}
PREFIX_CAT = {
    "OSNTC": "Networking · Technician", "OSNEC": "Networking · Engineer", "OSITC": "Information Technology · Technician",
    "OSDCTC": "Data Center · Technician", "OSDCEC": "Data Center · Engineer", "OSFOTC": "Fiber Optics · Technician",
    "OSFOEC": "Fiber Optics · Engineer", "OSETC": "Electrical · Technician", "OSEEC": "Electrical · Engineer",
    "OSSTC": "Semiconductor · Technician", "OSSEC": "Semiconductor · Engineer", "OSRTC": "Robotics · Technician",
    "OSREC": "Robotics · Engineer", "OSFTC": "Firmware · Technician", "OSFEC": "Firmware · Engineer",
    "OSPython": "Python", "OSC++": "C++", "OSCPP": "C++", "OSHRE": "Hashboard Repair Engineering",
    "OSPCB": "Printed Circuit Boards", "OSHE": "History of Engineering", "OSHMS": "History of Materials Science",
    "OSHTML": "HTML", "OSCSS": "CSS", "OSJavaScript": "JavaScript", "OSJS": "JavaScript", "OSSQL": "SQL",
    "OSPHP": "PHP", "OSGo": "Go", "OSJava": "Java", "OSBash": "Bash", "OSPowerShell": "PowerShell",
    "OSSolidity": "Solidity", "OSRust": "Rust", "OSLTC": "Leadership", "OSTypeScript": "TypeScript",
    "OSKotlin": "Kotlin", "OSSwift": "Swift", "OSRuby": "Ruby", "OSCSharp": "C#", "OSC#": "C#", "OSC": "C",
}
PREFIX_RE = re.compile(r"^\s*(OS[A-Za-z+#]+)\.\d{1,3}\b")


def get(url, tries=5):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read()), r.headers
        except urllib.error.HTTPError as e:
            if e.code == 400:
                return [], {}
            time.sleep(2 * (i + 1))
        except Exception:
            time.sleep(2 * (i + 1))
    raise SystemExit(f"failed: {url}")


def paged(site, kind, params):
    out, page = [], 1
    while True:
        q = dict(params, per_page=100, page=page)
        data, hdr = get(API.format(site=site, kind=kind) + "?" + urllib.parse.urlencode(q))
        if not data:
            break
        out += data
        total = int(hdr.get("X-WP-TotalPages", page)) if hdr else page
        print(f"{site} {kind} page {page}/{total}: {len(out)}", flush=True)
        if page >= total:
            break
        page += 1
    return out


def norm(t):
    t = html.unescape(re.sub(r"<[^>]+>", "", t or "")).replace("\xa0", " ")
    return re.sub(r"[^a-z0-9]+", "", t.lower())


def title_text(t):
    return html.unescape(re.sub(r"<[^>]+>", "", t or "")).replace("\xa0", " ").strip()


# 1. All BitcoinVersus.tech published posts (light fields), then pick lessons.
bv_all = paged(BV, "posts", {"_fields": "id,slug,title,categories,date"})
lessons = []
for p in bv_all:
    t = title_text(p["title"]["rendered"])
    m = PREFIX_RE.match(t)
    in_cat = [c for c in p.get("categories", []) if c in LESSON_CATS]
    if m or in_cat:
        lessons.append(dict(p, _title=t, _prefix=m.group(1) if m else None, _cats=in_cat))
print("BV posts", len(bv_all), "lessons", len(lessons))

# 2. Everything already on OpenCert.
oc = paged(OC, "posts", {"_fields": "id,slug,title"})
oc_slugs = {p["slug"] for p in oc}
oc_titles = {norm(p["title"]["rendered"]) for p in oc}
oc_cats = {html.unescape(c["name"]): urllib.parse.unquote(c["slug"]) for c in paged(OC, "categories", {"_fields": "name,slug"})}
print("OpenCert categories", len(oc_cats))
missing = [l for l in lessons if l["slug"] not in oc_slugs and norm(l["title"]["rendered"]) not in oc_titles]
print("OpenCert posts", len(oc), "missing", len(missing))


def category_for(l):
    if l["_prefix"] and l["_prefix"] in PREFIX_CAT:
        return PREFIX_CAT[l["_prefix"]]
    if l["_prefix"]:
        return l["_prefix"][2:] or "Tech Docs"
    for c in (34922710, 346871, 792709720, 792778074, 792614178, 792614177, 547916683, 33950611, 793675377, 2509703):
        if c in l["_cats"]:
            return LESSON_CATS[c]
    return "Tech Docs"


# 3. Fetch full rendered content for the missing lessons.
full = {}
ids = [l["id"] for l in missing]
for i in range(0, len(ids), 50):
    chunk = ids[i:i + 50]
    data, _ = get(API.format(site=BV, kind="posts") + "?" + urllib.parse.urlencode(
        {"include": ",".join(map(str, chunk)), "per_page": 100, "_fields": "id,date,date_gmt,slug,title,content,excerpt,link"}))
    for p in data:
        full[p["id"]] = p
    print("content", len(full), "/", len(ids), flush=True)

YT = re.compile(r'<figure class="wp-block-embed[^"]*youtube[^"]*"[^>]*>\s*<div class="wp-block-embed__wrapper">\s*'
                r'(?:<span[^>]*>\s*)?<iframe[^>]*src="https?://www\.youtube(?:-nocookie)?\.com/embed/([A-Za-z0-9_-]{6,})[^"]*"[^>]*>\s*</iframe>'
                r'(?:\s*</span>)?\s*</div>(\s*<figcaption[^>]*>.*?</figcaption>)?\s*</figure>', re.S)
YT_IFRAME = re.compile(r'<iframe[^>]*src="https?://www\.youtube(?:-nocookie)?\.com/embed/([A-Za-z0-9_-]{6,})[^"]*"[^>]*>\s*</iframe>', re.S)
TW = re.compile(r'<blockquote class="twitter-tweet"[^>]*>.*?<a href="(https://(?:twitter|x)\.com/[^/"]+/status/\d+)[^"]*">[^<]*</a>\s*</blockquote>', re.S)


def yt_block(vid, cap=""):
    url = f"https://www.youtube.com/watch?v={vid}"
    return ('<!-- wp:embed {"url":"%s","type":"video","providerNameSlug":"youtube","responsive":true,'
            '"className":"wp-embed-aspect-16-9 wp-has-aspect-ratio"} -->\n<figure class="wp-block-embed is-type-video '
            'is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">\n'
            '%s\n</div>%s</figure>\n<!-- /wp:embed -->' % (url, url, cap or ""))


def clean(content, link):
    c = content
    c = re.sub(r'<div class="sharedaddy.*$', "", c, flags=re.S)
    c = re.sub(r"<div id=['\"]jp-relatedposts.*$", "", c, flags=re.S)
    c = re.sub(r"<script\b.*?</script>", "", c, flags=re.S)
    c = YT.sub(lambda m: yt_block(m.group(1), m.group(2) or ""), c)
    c = YT_IFRAME.sub(lambda m: f"\n\nhttps://www.youtube.com/watch?v={m.group(1)}\n\n", c)
    c = TW.sub(lambda m: f"\n\n{m.group(1)}\n\n", c)
    c = c.strip() + (f'\n\n<!-- wp:paragraph -->\n<p><em>OpenCert curriculum archive. '
                     f'<a href="{html.escape(link)}">Original published lesson</a>.</em></p>\n<!-- /wp:paragraph -->')
    return c


def cdata(s):
    return "<![CDATA[" + s.replace("]]>", "]]]]><![CDATA[>") + "]]>"


def slugify(s):
    s = s.replace("·", "-").replace("+", "plus").replace("#", "sharp")
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def item(l):
    p = full[l["id"]]
    cat = category_for(l)
    d = p["date"].replace("T", " ")
    dg = (p.get("date_gmt") or p["date"]).replace("T", " ")
    pub = datetime.datetime.fromisoformat(p["date_gmt"] or p["date"]).strftime("%a, %d %b %Y %H:%M:%S +0000")
    return f"""
<item>
<title>{cdata(title_text(p['title']['rendered']))}</title>
<link>https://opencert.wordpress.com/{p['slug']}/</link>
<pubDate>{pub}</pubDate>
<dc:creator>{cdata('opencert')}</dc:creator>
<guid isPermaLink="false">opencert-bv-{p['id']}</guid>
<description></description>
<content:encoded>{cdata(clean(p['content']['rendered'], p['link']))}</content:encoded>
<excerpt:encoded>{cdata(html.unescape(re.sub(r'<[^>]+>', '', p['excerpt']['rendered'])).strip())}</excerpt:encoded>
<wp:post_date>{cdata(d)}</wp:post_date>
<wp:post_date_gmt>{cdata(dg)}</wp:post_date_gmt>
<wp:comment_status>{cdata('open')}</wp:comment_status>
<wp:ping_status>{cdata('closed')}</wp:ping_status>
<wp:post_name>{cdata(p['slug'])}</wp:post_name>
<wp:status>{cdata('publish')}</wp:status>
<wp:post_parent>0</wp:post_parent>
<wp:menu_order>0</wp:menu_order>
<wp:post_type>{cdata('post')}</wp:post_type>
<wp:post_password>{cdata('')}</wp:post_password>
<wp:is_sticky>0</wp:is_sticky>
<category domain="category" nicename="{oc_cats.get(cat) or slugify(cat)}">{cdata(cat)}</category>
<wp:postmeta><wp:meta_key>{cdata('bitcoinversus_source_id')}</wp:meta_key><wp:meta_value>{cdata(str(p['id']))}</wp:meta_value></wp:postmeta>
</item>"""


HEAD = """<?xml version="1.0" encoding="UTF-8" ?>
<rss version="2.0" xmlns:excerpt="http://wordpress.org/export/1.2/excerpt/" xmlns:content="http://purl.org/rss/1.0/modules/content/"
 xmlns:wfw="http://wellformedweb.org/CommentAPI/" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:wp="http://wordpress.org/export/1.2/">
<channel>
<title>OpenCert lessons from BitcoinVersus.tech</title>
<link>https://opencert.wordpress.com</link>
<description>Lessons migrated from BitcoinVersus.tech</description>
<language>en-US</language>
<wp:wxr_version>1.2</wp:wxr_version>
<wp:base_site_url>https://wordpress.com/</wp:base_site_url>
<wp:base_blog_url>https://opencert.wordpress.com</wp:base_blog_url>
<wp:author><wp:author_login>{a}</wp:author_login><wp:author_display_name>{a}</wp:author_display_name></wp:author>
""".replace("{a}", cdata("opencert"))
TAIL = "\n</channel>\n</rss>\n"

usable = [l for l in sorted(missing, key=lambda x: x["date"]) if l["id"] in full]
parts, cur, size = [], [], 0
for l in usable:
    it = item(l)
    b = len(it.encode())
    if cur and size + b > MAX_BYTES:
        parts.append(cur); cur, size = [], 0
    cur.append(it); size += b
if cur:
    parts.append(cur)
files = []
for n, its in enumerate(parts, 1):
    f = OUT / f"opencert-missing-lessons-part{n:02d}.xml"
    f.write_text(HEAD + "".join(its) + TAIL, encoding="utf-8")
    raw = f.read_bytes()
    files.append({"file": str(f.relative_to(OUT.parents[1])), "items": len(its), "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()})

by_cat = {}
for l in usable:
    by_cat[category_for(l)] = by_cat.get(category_for(l), 0) + 1
with open(OUT / "missing.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["bv_id", "date", "category", "slug", "title"])
    for l in usable:
        w.writerow([l["id"], l["date"], category_for(l), l["slug"], l["_title"]])
report = {"generated": datetime.datetime.utcnow().isoformat() + "Z", "bitcoinversus_posts": len(bv_all),
          "bitcoinversus_lessons": len(lessons), "opencert_posts_before": len(oc), "missing": len(missing),
          "with_content": len(usable), "by_category": dict(sorted(by_cat.items(), key=lambda x: -x[1])), "parts": files}
(OUT / "report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False))
print(json.dumps(report, indent=2, ensure_ascii=False))
