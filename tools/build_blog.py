#!/usr/bin/env python3
"""Builds the blog in /blog from the Markdown files in content/blog.

    python3 tools/build_blog.py

Each file starts with a few "key: value" lines (title, labels, description, service,
related, picture), then a blank line, then the article. The file name is the page address.
Supported Markdown: ## and ### headings, paragraphs, **bold**, [links](page.html),
- and 1. lists, - [ ] checklists, > quotes, tables and ![images](path).

Also refreshes the "From the blog" block on the homepage and adds posts to sitemap.xml.
After adding a post, list its file name in ORDER and draw its picture with build_covers.py
("picture" describes it for screen readers).
"""
import json
import math
import re

from build_services import ARROW, BOOKING_URL, ROOT, SERVICES, SITE, e, footer, header

SRC = ROOT / "content" / "blog"
OUT = ROOT / "blog"
AUTHOR = dict(name="Nick Gheorghita", role="Founder, iWave Digital", url="https://www.linkedin.com/in/nick-gheorghita/", photo="nick")
LABELS = ["ABM", "LinkedIn", "Social Media", "Outbound", "Google Ads", "Websites", "AI Search"]
FEATURED = ["ask-for-an-opinion-not-a-meeting", "b2b-clients-on-linkedin", "what-is-abm"]  # homepage
ORDER = ["ask-for-an-opinion-not-a-meeting", "what-is-abm", "b2b-clients-on-linkedin", "recommended-by-chatgpt",
         "website-visitors-no-leads", "b2b-homepage-section-by-section", "704k-views-instagram-reel", "linkedin-email-or-both",
         "12-week-abm-campaign", "linkedin-lead-magnets", "google-ads-b2b-checks", "seo-vs-aeo-vs-geo", "good-website-in-days", "abm-buying-triggers", "founder-profile-or-company-page",
         "after-connection-accepted", "how-to-measure-abm", "why-outbound-gets-ignored", "linkedin-profile-checklist", "one-idea-week-of-content",
         "linkedin-for-manufacturing", "industrial-company-websites", "website-readable-for-ai", "google-ads-vs-linkedin-ads", "commenting-on-prospects-posts", "how-often-to-post-on-linkedin", "physical-mail-in-abm"]


# ----------------------------------------------------------------- Markdown
def inline(t):
    t = e(t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    def link(m):
        ext = ' target="_blank" rel="noopener"' if m.group(2).startswith("http") else ""
        return f'<a href="{m.group(2)}"{ext}>{m.group(1)}</a>'
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, t)


def size(path):
    from PIL import Image
    return Image.open((OUT / path).resolve()).size


def markdown(text):
    out = []
    for block in re.split(r"\n\s*\n", text.strip()):
        lines = block.split("\n")
        first = lines[0]
        if first.startswith("### "):
            out.append(f"<h3>{inline(first[4:])}</h3>")
        elif first.startswith("## "):
            out.append(f"<h2>{inline(first[3:])}</h2>")
        elif first.startswith("!["):
            alt, path = re.match(r"!\[(.*?)\]\((.*?)\)", first).groups()
            w, h = size(path)
            out.append(f'<img src="{path}" alt="{e(alt)}" width="{w}" height="{h}" loading="lazy" />')
        elif first.startswith("|"):
            rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lines]
            head = "".join(f'<th scope="col">{inline(c)}</th>' for c in rows[0])
            body = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows[2:])
            out.append(f'<div class="table-wrap" tabindex="0"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>')
        elif first.startswith("> "):
            out.append(f"<blockquote>{inline(' '.join(l.lstrip('> ') for l in lines))}</blockquote>")
        elif first.startswith("- [ ] "):
            out.append('<ul class="checks">' + "".join(f"<li>{inline(l[6:])}</li>" for l in lines) + "</ul>")
        elif first.startswith("- "):
            out.append("<ul>" + "".join(f"<li>{inline(l[2:])}</li>" for l in lines) + "</ul>")
        elif re.match(r"1\. ", first):
            out.append("<ol>" + "".join(f"<li>{inline(l.split('. ', 1)[1])}</li>" for l in lines) + "</ol>")
        else:
            out.append(f"<p>{inline(' '.join(lines))}</p>")
    return "\n".join("          " + b for b in out)


def load(slug):
    head, body = (SRC / f"{slug}.md").read_text(encoding="utf-8").split("\n\n", 1)
    p = dict(l.split(": ", 1) for l in head.split("\n"))
    p["slug"], p["body"] = slug, body
    p["labels"] = [x.strip() for x in p["labels"].split(",")]
    p["related"] = [x.strip() for x in p["related"].split(",")]
    assert set(p["labels"]) <= set(LABELS), (slug, p["labels"])
    assert all((ROOT / "assets" / "blog" / f"{slug}.{x}").exists() for x in ("webp", "jpg")), f"No picture for {slug}: run build_covers.py"
    p["minutes"] = max(1, math.ceil(len(body.split()) / 220))
    return p


# ----------------------------------------------------------------- templates
def key(label):
    return label.lower().replace(" ", "-")


def tags(p, link=None):
    cls = "rounded-full bg-brand-soft px-3 py-1 text-sm font-medium text-brand"
    if link is None:
        return "".join(f'<span class="{cls}">{l}</span>' for l in p["labels"])
    return "".join(f'<a href="{link}?label={key(l)}" class="{cls} transition hover:bg-brand hover:text-white">{l}</a>' for l in p["labels"])


def card(p, base="", heading="h2", picture="../assets/blog/", lazy=True):
    """Article card. picture is the path to the pictures; None leaves the picture out."""
    img = "" if picture is None else f'''
            <div class="overflow-hidden rounded-t-[23px]"><img src="{picture}{p["slug"]}.webp" alt="" width="1200" height="675" class="aspect-video w-full object-cover transition duration-500 group-hover:scale-[1.04]"{' loading="lazy"' if lazy else ""} /></div>'''
    return f'''          <article class="post-card group relative flex flex-col rounded-3xl border border-line bg-white transition hover:border-brand/40 hover:shadow-[0_24px_60px_-34px_rgba(85,77,241,.5)]" data-labels="{" ".join(key(l) for l in p["labels"])}">{img}
            <div class="flex flex-1 flex-col p-7">
              <div class="flex flex-wrap gap-2">{tags(p)}</div>
              <{heading} class="mt-5 text-xl font-semibold leading-snug tracking-tight"><a href="{base}{p["slug"]}.html" class="after:absolute after:inset-0 after:rounded-3xl group-hover:text-brand">{e(p["title"])}</a></{heading}>
              <p class="mt-3 leading-relaxed text-muted">{e(p["description"])}</p>
              <p class="mt-auto pt-6 text-sm text-muted">{p["minutes"]} min read</p>
            </div>
          </article>'''


def shell(title, desc, url, og_type, data, body, scripts="", image=("og-image.jpg", 630)):
    ld = "\n".join(f'  <script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>' for d in data)
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{e(title)}</title>
  <meta name="description" content="{e(desc)}" />
  <!-- Generated by tools/build_blog.py: edit the files in content/blog and re-run the script. -->
  <link rel="canonical" href="{url}" />
  <meta name="theme-color" content="#554DF1" />
  <link rel="icon" href="../favicon.ico" sizes="any" />
  <link rel="icon" type="image/png" sizes="32x32" href="../favicon-32x32.png" />
  <link rel="icon" type="image/png" sizes="16x16" href="../favicon-16x16.png" />
  <link rel="apple-touch-icon" href="../apple-touch-icon.png" />
  <link rel="manifest" href="../site.webmanifest" />

  <meta property="og:type" content="{og_type}" />
  <meta property="og:site_name" content="iWave Digital" />
  <meta property="og:title" content="{e(title)}" />
  <meta property="og:description" content="{e(desc)}" />
  <meta property="og:url" content="{url}" />
  <meta property="og:image" content="{SITE}/assets/{image[0]}" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="{image[1]}" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{e(title)}" />
  <meta name="twitter:description" content="{e(desc)}" />
  <meta name="twitter:image" content="{SITE}/assets/{image[0]}" />

  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="../assets/tailwind.css" />
  <link rel="stylesheet" href="../assets/site.css" />
{ld}
</head>

<body class="bg-white font-sans text-ink">
  <a href="#main" class="sr-only focus:not-sr-only focus:fixed focus:left-4 focus:top-4 focus:z-[100] focus:rounded-full focus:bg-ink focus:px-4 focus:py-2 focus:text-white">Skip to content</a>

{header("Blog")}

  <main id="main">
{body}
  </main>

{footer()}

  <script src="../assets/site.js"></script>{scripts}
</body>
</html>
'''


def crumbs(items):
    lis = "".join(f'<li><a href="{h}" class="hover:text-ink">{t}</a></li><li aria-hidden="true">/</li>' for t, h in items[:-1])
    return f'<nav aria-label="Breadcrumb" class="text-sm text-muted"><ol class="flex flex-wrap items-center gap-2">{lis}<li class="text-ink" aria-current="page">{e(items[-1][0])}</li></ol></nav>'


def person():
    return {"@type": "Person", "name": AUTHOR["name"], "jobTitle": "Founder", "url": AUTHOR["url"]}


def post_page(p, posts):
    url = f"{SITE}/blog/{p['slug']}.html"
    svc = next(s for s in SERVICES if s["slug"] == p["service"])
    related = "\n".join(card(posts[r], heading="h3") for r in p["related"])
    data = [
        {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"], "description": p["description"], "url": url, "mainEntityOfPage": url,
         "image": f"{SITE}/assets/blog/{p['slug']}.jpg", "keywords": p["labels"], "author": person(),
         "publisher": {"@type": "Organization", "name": "iWave Digital", "url": f"{SITE}/", "logo": f"{SITE}/assets/iwave-logo.png"}},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": f"{SITE}/blog/index.html"},
            {"@type": "ListItem", "position": 3, "name": p["title"], "item": url}]},
    ]
    body = f'''    <article class="mx-auto max-w-[760px] px-4 pb-16 pt-10 sm:px-6 sm:pb-24 sm:pt-16">
      {crumbs([("Home", "../index.html"), ("Blog", "index.html"), (p["title"], "")])}
      <div class="mt-8 flex flex-wrap gap-2">{tags(p, "index.html")}</div>
      <h1 class="mt-5 text-[34px] font-semibold leading-[1.1] tracking-[-0.03em] sm:text-5xl">{e(p["title"])}</h1>
      <div class="mt-7 flex items-center gap-3">
        <img src="../assets/team/{AUTHOR["photo"]}.webp" alt="" width="48" height="48" class="h-12 w-12 rounded-full object-cover" />
        <p class="leading-tight"><a href="{AUTHOR["url"]}" target="_blank" rel="noopener author" class="font-semibold hover:text-brand">{AUTHOR["name"]}</a><span class="mt-1 block text-sm text-muted">{AUTHOR["role"]} · {p["minutes"]} min read</span></p>
      </div>
      <img src="../assets/blog/{p["slug"]}.webp" alt="{e(p["picture"])}" width="1200" height="675" class="mt-9 aspect-video w-full rounded-3xl object-cover" fetchpriority="high" />
      <div class="article mt-10">
{markdown(p["body"])}
      </div>
      <aside class="mt-14 rounded-3xl bg-ink p-7 text-white sm:p-9">
        <h2 class="text-2xl font-semibold tracking-tight">Want help with this?</h2>
        <p class="mt-3 leading-relaxed text-white/75">Book a free 30-minute call and we'll look at where you are today and what we'd do first.</p>
        <div class="mt-6 flex flex-col items-start gap-4 sm:flex-row sm:items-center">
          <a href="{BOOKING_URL}" target="_blank" rel="noopener" class="group inline-flex items-center gap-4 rounded-full bg-white py-2 pl-6 pr-2 font-medium text-ink transition hover:bg-brand hover:text-white">Book a free discovery call<span class="flex h-10 w-10 items-center justify-center rounded-full bg-ink text-white transition group-hover:rotate-45" aria-hidden="true">{ARROW.format(s=14)}</span></a>
          <a href="../services/{svc["slug"]}.html" class="inline-flex min-h-[44px] items-center font-medium underline-offset-4 hover:underline">See {e(svc["name"])}</a>
        </div>
      </aside>
    </article>

    <section class="bg-surface py-16 sm:py-24">
      <div class="mx-auto max-w-site px-4 sm:px-6 lg:px-8">
        <h2 class="text-3xl font-semibold tracking-[-0.03em] sm:text-4xl">Keep <span class="font-serif font-normal italic">reading</span></h2>
        <div class="mt-10 grid gap-5 lg:grid-cols-3">
{related}
        </div>
      </div>
    </section>'''
    return shell(f"{p['title']} | iWave Digital", p["description"], url, "article", data, body, image=(f"blog/{p['slug']}.jpg", 675))


FILTER_JS = '''
  <script>
    // Label filter: works from the buttons and from links such as index.html?label=linkedin
    const buttons = [...document.querySelectorAll('[data-filter]')];
    const cards = [...document.querySelectorAll('.post-card')];
    const count = document.querySelector('[data-count]');
    const apply = (label, push) => {
      if (!buttons.some((b) => b.dataset.filter === label)) label = 'all';
      let shown = 0;
      cards.forEach((c) => {
        const on = label === 'all' || c.dataset.labels.split(' ').includes(label);
        c.classList.toggle('hidden', !on); c.classList.toggle('flex', on); shown += on;
      });
      buttons.forEach((b) => {
        const on = b.dataset.filter === label;
        b.setAttribute('aria-pressed', String(on));
        b.classList.toggle('bg-ink', on); b.classList.toggle('text-white', on); b.classList.toggle('border-ink', on);
        b.classList.toggle('bg-white', !on); b.classList.toggle('border-line', !on);
      });
      count.textContent = `${shown} ${shown === 1 ? 'article' : 'articles'}`;
      if (push) history.replaceState(null, '', label === 'all' ? location.pathname : `?label=${label}`);
    };
    buttons.forEach((b) => b.addEventListener('click', () => apply(b.dataset.filter, true)));
    apply(new URLSearchParams(location.search).get('label') || 'all', false);
  </script>'''


def index_page(posts):
    desc = "Practical guides on account-based marketing, LinkedIn, outbound, social media, Google Ads, websites and AI search for B2B teams, with real numbers from client work."
    url = f"{SITE}/blog/index.html"
    btn = "min-h-[44px] rounded-full border px-5 text-[15px] font-medium transition hover:border-ink"
    filters = "".join(f'<button type="button" class="{btn} {"border-ink bg-ink text-white" if k == "all" else "border-line bg-white"}" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{t}</button>'
                      for k, t in [("all", "All")] + [(key(l), l) for l in LABELS])
    cards = "\n".join(card(p, lazy=i > 2) for i, p in enumerate(posts.values()))
    data = [{"@context": "https://schema.org", "@type": "Blog", "name": "iWave Digital Blog", "description": desc, "url": url,
             "blogPost": [{"@type": "BlogPosting", "headline": p["title"], "url": f"{SITE}/blog/{p['slug']}.html", "author": person()} for p in posts.values()]}]
    body = f'''    <section class="relative -mt-[76px] overflow-hidden pt-[76px]">
      <div class="glow left-[-10%] top-0 h-[420px] w-[420px] bg-brand/20" aria-hidden="true"></div>
      <div class="glow right-[-8%] top-[10%] h-[420px] w-[420px] bg-sky/20" aria-hidden="true"></div>
      <div class="relative mx-auto max-w-site px-4 pb-10 pt-12 sm:px-6 sm:pt-20 lg:px-8">
        <h1 class="max-w-3xl text-[42px] font-semibold leading-[1.04] tracking-[-0.035em] sm:text-6xl">Notes on winning <span class="font-serif font-normal italic">B2B clients</span></h1>
        <p class="mt-6 max-w-2xl text-lg leading-relaxed text-muted sm:text-xl">Practical guides on ABM, LinkedIn, outbound, ads, websites and AI search, with real numbers from client work.</p>
        <div class="mt-9 flex flex-wrap gap-2" role="group" aria-label="Filter articles by label">{filters}</div>
      </div>
    </section>
    <section class="pb-16 pt-4 sm:pb-28">
      <div class="mx-auto max-w-site px-4 sm:px-6 lg:px-8">
        <p class="text-sm text-muted" data-count aria-live="polite">{len(posts)} articles</p>
        <div class="mt-5 grid gap-5 md:grid-cols-2 lg:grid-cols-3">
{cards}
        </div>
      </div>
    </section>'''
    return shell("Blog: ABM, LinkedIn & B2B Growth | iWave Digital", desc, url, "website", data, body, FILTER_JS)


def home_block(posts):
    cards = "\n".join(card(posts[s], base="blog/", heading="h3", picture=None) for s in FEATURED)
    return f'''    <section id="blog" class="bg-surface py-16 sm:py-32">
      <div class="mx-auto max-w-site px-4 sm:px-6 lg:px-8">
        <div class="flex flex-col justify-between gap-6 md:flex-row md:items-end">
          <h2 class="text-4xl font-semibold tracking-[-0.03em] sm:text-6xl">From <span class="font-serif font-normal italic">the blog</span></h2>
          <a href="blog/index.html" class="inline-flex h-11 items-center self-start rounded-full border border-line bg-white px-5 text-[15px] font-medium transition hover:border-ink md:self-auto">See all articles</a>
        </div>
        <div class="swipe-row -mx-4 mt-10 flex snap-x snap-mandatory gap-4 overflow-x-auto px-4 pb-2 sm:-mx-6 sm:px-6 lg:mx-0 lg:grid lg:grid-cols-3 lg:gap-6 lg:overflow-visible lg:px-0 lg:pb-0">
{cards}
        </div>
      </div>
    </section>
'''


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    missing = {f.stem for f in SRC.glob("*.md")} ^ set(ORDER)
    assert not missing, f"ORDER and content/blog don't match: {missing}"
    posts = {s: load(s) for s in ORDER}
    for p in posts.values():
        (OUT / f"{p['slug']}.html").write_text(post_page(p, posts), encoding="utf-8")
    (OUT / "index.html").write_text(index_page(posts), encoding="utf-8")

    home = ROOT / "index.html"
    s = home.read_text(encoding="utf-8")
    s = re.sub(r"(<!-- BLOG:START.*?-->\n).*?(    <!-- BLOG:END -->)", lambda m: m.group(1) + home_block(posts) + m.group(2), s, flags=re.S)
    home.write_text(s, encoding="utf-8")

    sm = ROOT / "sitemap.xml"
    x = re.sub(r"  <url><loc>[^<]*/blog/[^\n]*\n", "", sm.read_text())
    urls = [(f"{SITE}/blog/index.html", "0.8")] + [(f"{SITE}/blog/{s}.html", "0.6") for s in posts]
    for svc in SERVICES:
        u = f"{SITE}/services/{svc['slug']}.html"
        if u not in x:
            urls.insert(0, (u, "0.8"))
    x = x.replace("</urlset>", "".join(f"  <url><loc>{u}</loc><priority>{p}</priority></url>\n" for u, p in urls) + "</urlset>")
    sm.write_text(x)
    print(f"{len(posts)} posts, blog index, homepage block and sitemap updated")
