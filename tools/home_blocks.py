"""Visual blocks on the homepage. build_services.py writes them between the HOME-…:START/END markers in index.html.

Styles: "Homepage visuals" in assets/site.css. Behaviour: assets/service-pages.js (scenes) and assets/home.js.
Messages, companies and dates in the illustrations are made-up examples.
"""
import google_ads_blocks as ads
import service_visuals as vis
from service_visuals import SERIF, bar, disc, ic

def _grid(cells, on, step, cls=""):
    """Small calendar grid; the cell numbered `on` gets picked at `step`."""
    return "".join(f'<span class="relative aspect-square rounded-lg bg-surface {cls}">{f"""<span class="absolute inset-0 flex items-center justify-center rounded-lg bg-brand text-white" data-at="{step}">{ic(vis.TICK, 14, 3.2)}</span>""" if i == on else ""}</span>' for i in range(cells))


# ---------- Pick your goal ----------
_S = {
    "website": ("website-design-development", "Website Design &amp; Development", vis.SCREEN),
    "ads": ("google-ads-lead-generation", "Google Ads Lead Generation", vis.SEARCH),
    "linkedin": ("linkedin-client-acquisition", "LinkedIn Client Acquisition System", vis.LINKEDIN),
    "outbound": ("smart-outbound-framework", "Smart Outbound Framework", vis.EMAIL),
    "social": ("social-media-brand-growth", "Social Media &amp; Brand Growth", vis.HEART),
    "abm": ("account-based-marketing", "Account-Based Marketing", vis.TARGET),
}
_GOALS = [
    ("website", "A better website", vis.SCREEN, "Give people a reason to get in touch", vis.WEBSITE_ART[2],
     [("website", "A clear, custom website that turns visitors into enquiries."), ("ads", "Then bring in people who are already searching for you.")]),
    ("leads", "More leads", vis.GROW, "Start more conversations with buyers", vis.OUTBOUND_ART[2],
     [("linkedin", "Content and messages that lead to booked calls."), ("outbound", "Personal email and LinkedIn outreach to the right people."), ("ads", "Be there when buyers search on Google.")]),
    ("visible", "More visibility", vis.HEART, "Be the name people remember", vis.LINKEDIN_ART[1],
     [("social", "Regular posts, carousels and reels, planned and published for you."), ("linkedin", "Build your own name as an expert in your field.")]),
    ("accounts", "Bigger clients", vis.TARGET, "Win the companies on your wish list", vis.ABM_ART[0],
     [("abm", "A short list of companies, and personal messages to everyone who decides."), ("outbound", "Reach more companies like your best clients.")]),
]


def _svc(key, why):
    slug, name, icon = _S[key]
    return f'''<li><a href="services/{slug}.html" class="group flex items-center gap-4 rounded-2xl bg-white p-4 shadow-sm transition hover:-translate-y-0.5 hover:shadow-[0_20px_40px_-26px_rgba(85,77,241,.8)] sm:p-5"><span class="flex h-12 w-12 shrink-0 items-center justify-center rounded-2xl bg-brand-soft text-brand" aria-hidden="true">{ic(icon, 22)}</span><span class="flex-1"><span class="block font-semibold leading-snug sm:text-lg">{name}</span><span class="mt-1 block leading-snug text-muted">{why}</span></span><span class="text-brand transition group-hover:translate-x-1" aria-hidden="true">{ic('<path d="M5 12h14M13 6l6 6-6 6"/>', 18, 2.4)}</span></a></li>'''


_tabs = "".join(f'<button type="button" class="pick" aria-pressed="{"true" if i == 0 else "false"}" aria-controls="goal-{k}" data-goal="{k}">{ic(p, 18)}{t}</button>' for i, (k, t, p, *_r) in enumerate(_GOALS))
_panels = "".join(f'''
            <div id="goal-{k}" class="goal grid gap-6 lg:grid-cols-[1fr_1.25fr] lg:gap-14" data-goal-panel="{k}">
              <div class="flex flex-col justify-center"><h3 class="text-2xl font-semibold tracking-tight sm:text-3xl">{h}</h3><div class="goal-art mt-6 hidden h-[230px] items-center justify-center rounded-3xl bg-white/60 p-5 sm:flex" aria-hidden="true">{art}</div></div>
              <ul class="flex flex-col justify-center gap-3">{"".join(_svc(*s) for s in svcs)}</ul>
            </div>''' for k, _t, _p, h, art, svcs in _GOALS)
GOALS = f'''    <section id="goals" class="pt-10 sm:pt-16">
      <div class="mx-auto max-w-site px-4 sm:px-6 lg:px-8">
        <div class="rounded-[32px] bg-gradient-to-br from-brand-soft via-surface to-sky-soft p-5 py-8 sm:p-12" data-goals>
          <h2 class="text-4xl font-semibold tracking-[-0.03em] sm:text-5xl">What do you need <span class="font-serif font-normal italic">most right now?</span></h2>
          <div class="goal-tabs mt-7 grid grid-cols-2 gap-2 sm:flex sm:flex-wrap" role="group" aria-label="Choose your goal">{_tabs}</div>
          <div class="goals mt-8 space-y-10" aria-live="polite">{_panels}
          </div>
        </div>
      </div>
    </section>'''

# ---------- Service previews (same order as the list) ----------
_PREVIEWS = [(vis.LINKEDIN_ART[2], "from-brand-soft to-sky-soft"), (vis.ABM_MAP, "from-sky-soft to-brand-soft"), (vis.OUTBOUND_ART[1], "from-brand-soft to-sky-soft"),
             (vis.SOCIAL_ART[1], "from-sky-soft to-brand-soft"), (vis.WEBSITE_ART[1], "from-brand-soft to-sky-soft"), (ads.PILLAR_ART[0], "from-sky-soft to-brand-soft")]
PREVIEWS = "\n".join(f'          <div class="svc-art-item" data-art="{i}"><div class="svc-prev scene flex h-[290px] items-center justify-center rounded-[28px] bg-gradient-to-br {c} p-6 text-left ring-1 ring-white">{a}</div></div>' for i, (a, c) in enumerate(_PREVIEWS))


# ---------- Work cards: a glimpse of the real result ----------
def _work(img, w, h, bg):
    return f'''            <div class="work-top relative flex flex-col overflow-hidden {bg} p-7 text-white">
              <img src="assets/case-studies/{img}.webp" alt="" width="{w}" height="{h}" class="work-shot" loading="lazy" />'''


WORK = [_work("keeyora/card", 760, 304, "bg-gradient-to-b from-[#8F89FF] to-brand"), _work("social/oerp-page", 900, 480, "bg-gradient-to-b from-sky to-sky-dark"), _work("aktive-clients/card", 760, 304, "bg-gradient-to-b from-[#3A3680] to-ink")]

# ---------- Closing banner ----------
CALENDAR = f'''            <div class="scene mx-auto w-full max-w-[380px]" role="img" aria-label="Illustration: choosing a day and time, and the call is booked" data-scene="4" data-ms="1200">
              <div class="relative pb-12 text-ink" aria-hidden="true">
                <div class="rounded-3xl bg-white p-5 shadow-[0_40px_80px_-30px_rgba(10,10,40,.7)] sm:p-6">
                  <p class="flex items-center justify-between font-semibold">Pick a day<span class="text-brand">{ic(vis.CALENDAR, 20)}</span></p>
                  <div class="mt-4 grid grid-cols-5 gap-2 text-center text-xs font-medium text-muted"><span>Mon</span><span>Tue</span><span>Wed</span><span>Thu</span><span>Fri</span>{_grid(15, 8, 2)}</div>
                  <div class="mt-4 grid grid-cols-3 gap-2 text-center text-sm font-semibold"><span class="rounded-xl bg-surface py-2.5">9:00</span><span class="relative rounded-xl bg-surface py-2.5">10:00<span class="absolute inset-0 flex items-center justify-center rounded-xl bg-brand text-white" data-at="3">10:00</span></span><span class="rounded-xl bg-surface py-2.5">11:30</span></div>
                </div>
                <div class="absolute bottom-0 right-3 flex items-center gap-3 rounded-2xl bg-ink py-3 pl-3 pr-5 text-white shadow-2xl" data-at="4">{disc(vis.TICK, "bg-brand text-white", "h-10 w-10", 19)}<span class="leading-tight"><span class="block text-xs text-white/70">All set</span><span class="mt-0.5 block font-semibold">Your call is booked</span></span></div>
              </div>
            </div>'''

BLOCKS = {"GOALS": GOALS, "PREVIEWS": PREVIEWS, "WORK-1": WORK[0], "WORK-2": WORK[1], "WORK-3": WORK[2], "CALENDAR": CALENDAR}
