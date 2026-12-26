"""Animated heroes, card illustrations and interactive blocks for the service pages.

Used by build_services.py (the Google Ads page has its own file, google_ads_blocks.py).
Styles: "Service page visuals" in assets/site.css. Behaviour: assets/service-pages.js.
In a hero, data-at="3" means "appears at step 3"; without JavaScript everything is visible.
All names, messages and companies in these illustrations are made-up examples.
"""
import html
import json

SERIF = '<span class="font-serif font-normal italic">'


def ic(path, size=18, sw=2):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{path}</svg>'


TICK = '<path d="m5 12 5 5L20 7"/>'
CROSS = '<path d="M6 6l12 12M18 6 6 18"/>'
PERSON = '<circle cx="12" cy="8" r="4"/><path d="M5 20a7 7 0 0 1 14 0"/>'
LINKEDIN = '<rect x="3" y="3" width="18" height="18" rx="4"/><path d="M8 11v5M8 8v.01M12 16v-5M16 16v-3a2 2 0 0 0-4 0"/>'
INSTAGRAM = '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><path d="M17 7v.01"/>'
FACEBOOK = '<path d="M17 3h-3a4 4 0 0 0-4 4v3H7v4h3v7h4v-7h3l1-4h-4V7a1 1 0 0 1 1-1h2z"/>'
EMAIL = '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="m4 7 8 6 8-6"/>'
LETTER = '<path d="M4 10v9h16v-9l-8-6z"/><path d="m4 10 8 5 8-5"/>'
CALENDAR = '<rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4"/>'
HEART = '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.600-7 10-7 10z"/>'
BUILDING = '<path d="M5 21V5a2 2 0 0 1 2-2h7a2 2 0 0 1 2 2v16M16 10h2a2 2 0 0 1 2 2v9M3 21h18M9 7h3M9 11h3M9 15h3"/>'
PLAY = '<path d="M8 5v14l11-7z"/>'
SEARCH = '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.800-3.800"/>'
CHART = '<path d="M5 20V10M12 20V4M19 20v-7"/>'
PEN = '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="m13 7 4 4"/>'
CHAT = '<path d="M4 5h16v11H9l-5 4z"/>'
SLIDERS = '<path d="M4 7h9M17 7h3M4 17h3M11 17h9"/><circle cx="15" cy="7" r="2"/><circle cx="9" cy="17" r="2"/>'
SHIELD = '<path d="M12 3 5 6v6c0 4.500 3 7.500 7 9 4-1.500 7-4.500 7-9V6z"/><path d="m9 12 2 2 4-4"/>'
TARGET = '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3"/>'
PEOPLE = '<circle cx="9" cy="8" r="3.500"/><path d="M3 20a6 6 0 0 1 12 0M16 5a3.500 3.500 0 0 1 0 6.500M18 14.500a6 6 0 0 1 3 5.500"/>'
GROW = '<path d="M4 17l6-6 4 4 6-8M15 7h5v5"/>'
PHONE = '<rect x="7" y="3" width="10" height="18" rx="2.500"/><path d="M11 18h2"/>'
SCREEN = '<rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21h8M12 17v4"/>'
PLUG = '<path d="M9 3v5M15 3v5M6 8h12v3a6 6 0 0 1-12 0zM12 17v4"/>'
ROCKET = '<path d="M12 15l-3-3c1-5 4-8 10-9-1 6-4 9-9 10zM9 12H5l2-4 4-.5M12 15v4l4-2 .5-4M5 19l2-2"/>'
LAYERS = '<path d="m12 3 9 5-9 5-9-5zM3 13l9 5 9-5"/>'

ICONS = {
    "linkedin": [LAYERS, PERSON, PEN, CHAT, CALENDAR, GROW],
    "abm": [SEARCH, PEOPLE, LINKEDIN, EMAIL, LETTER, CHART],
    "outbound": [TARGET, PEOPLE, SHIELD, EMAIL, LINKEDIN, CHAT],
    "social": [SEARCH, TARGET, PEN, CALENDAR, CHART, SLIDERS],
    "website": [PEN, CHAT, PHONE, SEARCH, PLUG, ROCKET],
}


# ---------- small building blocks ----------
def bar(w, cls="bg-line", h="h-2"):
    return f'<span class="block {h} rounded-full {cls}" style="width:{w}%"></span>'


def disc(path, cls="bg-brand text-white", size="h-10 w-10", s=18):
    return f'<span class="flex {size} shrink-0 items-center justify-center rounded-full {cls}">{ic(path, s)}</span>'


def frame(label, steps, inner, popup):
    """Hero illustration: a soft panel, a scene that plays in steps, and a result card at the end."""
    small, big, icon = popup
    return f'''        <div class="scene rise rise-3 relative min-w-0 rounded-[32px] bg-gradient-to-br from-brand-soft via-white to-sky-soft p-4 pb-24 ring-1 ring-line sm:p-7 sm:pb-24" role="img" aria-label="Illustration: {label}" data-scene="{steps}">
          <div aria-hidden="true">
{inner}
            <div class="absolute bottom-5 right-4 flex items-center gap-3 rounded-2xl bg-ink py-3 pl-3 pr-5 text-white shadow-[0_24px_50px_-18px_rgba(10,10,15,.6)] sm:right-7" data-at="{steps}">
              <span class="flex h-10 w-10 items-center justify-center rounded-xl bg-brand">{ic(icon, 20)}</span>
              <span class="leading-tight"><span class="block text-xs text-white/70">{small}</span><span class="mt-0.5 block font-semibold">{big}</span></span>
            </div>
          </div>
        </div>'''


def section(title_a, title_b, sub, body, dark=False, name="INTERACTIVE"):
    if dark:
        shell, subc = "bg-ink text-white", "text-white/75"
        glow = '''          <div class="glow -left-24 -top-24 h-[340px] w-[340px] bg-brand/50" aria-hidden="true"></div>
          <div class="glow -bottom-32 -right-20 h-[340px] w-[340px] bg-sky/40" aria-hidden="true"></div>
'''
    else:
        shell, subc, glow = "bg-gradient-to-br from-brand-soft via-surface to-sky-soft", "text-muted", ""
    return f'''
    <!-- ============ {name} ============ -->
    <section class="pb-16 sm:pb-28">
      <div class="mx-auto max-w-site px-4 sm:px-6 lg:px-8">
        <div class="relative overflow-hidden rounded-[32px] {shell} p-5 py-8 sm:p-12">
{glow}          <div class="relative">
            <h2 class="text-4xl font-semibold tracking-[-0.03em] sm:text-5xl">{title_a} {SERIF}{title_b}</span></h2>
            <p class="mt-4 max-w-2xl text-lg leading-relaxed {subc}">{sub}</p>
{body}
          </div>
        </div>
      </div>
    </section>
'''


def slider(key, label, lo, hi, step, value, shown, cls="", light=False):
    return f'''              <div class="{cls}">
                <div class="flex items-baseline justify-between gap-4"><label for="r-{key}" class="{"text-muted" if light else "text-white/80"}">{label}</label><output for="r-{key}" class="text-xl font-semibold" data-out="{key}">{shown}</output></div>
                <input id="r-{key}" type="range" min="{lo}" max="{hi}" step="{step}" value="{value}" class="calc-range {"calc-range--light" if light else ""} mt-1" data-in="{key}" />
              </div>'''


def pick(group, items, selected=0):
    """Row of buttons where one is selected. items: (key, label, icon or '')"""
    out = "".join(f'<button type="button" class="pick" aria-pressed="{"true" if i == selected else "false"}" data-{group}="{k}">{ic(p, 18) if p else ""}{l}</button>' for i, (k, l, p) in enumerate(items))
    return f'<div class="flex flex-wrap gap-2">{out}</div>'


WHITE = "rounded-2xl bg-white p-4 shadow-[0_18px_40px_-22px_rgba(10,10,15,.4)]"
LILAC = "bg-[#DCDBF3]"


# ================= LINKEDIN =================
LINKEDIN_HERO = frame("a LinkedIn post earns a comment, the comment becomes a conversation and the conversation becomes a booked call", 5, f'''
            <div class="rounded-3xl bg-white p-5 shadow-[0_24px_50px_-28px_rgba(85,77,241,.55)]">
              <div class="flex items-center gap-3">{disc(PERSON)}<span class="leading-tight"><span class="block text-sm font-semibold">You</span><span class="mt-0.5 block text-xs text-muted">Founder, helping B2B teams grow</span></span><span class="ml-auto text-brand">{ic(LINKEDIN, 22)}</span></div>
              <p class="mt-4 font-semibold leading-snug">5 questions to ask before you hire your next supplier</p>
              <div class="mt-3 space-y-2">{bar(94)}{bar(72)}</div>
              <div class="mt-4 flex items-center gap-5 border-t border-line pt-3 text-xs font-medium text-muted"><span class="flex items-center gap-1.5 text-brand">{ic(HEART, 16)}Liked by buyers</span><span class="flex items-center gap-1.5">{ic(CHAT, 16)}Comments</span></div>
            </div>
            <div class="mt-3 flex items-start gap-3 rounded-2xl bg-white/80 p-3.5" data-at="2">{disc(PERSON, "bg-sky-soft text-sky-dark", "h-8 w-8", 15)}<span class="text-sm leading-snug"><span class="block font-semibold">Head of Operations</span>Really useful. Question 3 is the one we missed.</span></div>
            <div class="mt-4 space-y-2 text-sm">
              <p class="ml-auto w-fit max-w-[85%] rounded-2xl rounded-br-md bg-brand px-4 py-2.5 text-white" data-at="3">Glad it helped. Want to compare notes this week?</p>
              <p class="w-fit max-w-[85%] rounded-2xl rounded-bl-md bg-white px-4 py-2.5 shadow-sm" data-at="4">Yes, Thursday works.</p>
            </div>''', ("New call booked", "Thursday, 10:00", CALENDAR))

LINKEDIN_ART = [
    f'''<div class="w-full max-w-[250px] overflow-hidden rounded-2xl bg-white shadow-[0_18px_40px_-22px_rgba(10,10,15,.45)]"><span class="block h-14 bg-gradient-to-r from-brand to-sky"></span><div class="px-4 pb-4"><span class="-mt-7 flex h-14 w-14 items-center justify-center rounded-full bg-brand-soft text-brand ring-4 ring-white">{ic(PERSON, 24)}</span><span class="mt-2 block text-sm font-semibold">A clear headline</span><span class="mt-2 block">{bar(90)}</span><span class="mt-3 flex h-8 items-center justify-center rounded-full bg-brand text-xs font-semibold text-white">Book a call</span></div></div>''',
    f'''<div class="relative h-[164px] w-full max-w-[250px]"><div class="absolute left-0 top-0 w-[80%] -rotate-3 {WHITE}"><span class="text-xs font-semibold text-muted">Value post</span><span class="mt-3 block space-y-2">{bar(95)}{bar(70)}</span></div><div class="absolute bottom-0 right-0 w-[86%] rotate-2 {WHITE}"><span class="flex items-center justify-between text-xs font-semibold text-brand">Lead magnet{ic(HEART, 16)}</span><span class="mt-2 block text-sm font-semibold">Comment "guide" and I'll send it over</span><span class="mt-3 block">{bar(80, LILAC)}</span></div></div>''',
    f'''<div class="w-full max-w-[250px] space-y-2 text-sm"><p class="flex items-center gap-2 rounded-full bg-white py-1.5 pl-1.5 pr-4 font-medium shadow-sm">{disc(TICK, "bg-brand text-white", "h-7 w-7", 14)}Matches your ideal client</p><p class="ml-auto w-fit rounded-2xl rounded-br-md bg-brand px-4 py-2.5 leading-snug text-white">Saw you're opening a second office. How's hiring going?</p><p class="w-fit rounded-2xl rounded-bl-md bg-white px-4 py-2.5 shadow-sm">Good timing, actually.</p></div>''',
]

_CHECKS = [
    ("photo", "A clear, friendly photo", "Start with a clear photo of your face. People reply to people."),
    ("banner", "A banner that says what you do", "Use the banner to say who you help and how. It's the biggest space on your profile."),
    ("headline", "A headline about your clients, not your job title", "Rewrite your headline so a client knows in one line what you can do for them."),
    ("about", "An About section with proof", "Add one or two real client results to your About section."),
    ("featured", "A featured link to book a call", "Feature a link to your calendar, so interested people know the next step."),
    ("posts", "At least one useful post a week", "Post something useful every week, so your profile looks active when buyers visit."),
]
_boxes = "".join(f'<li><label class="flex min-h-[52px] cursor-pointer items-center gap-3.5 rounded-2xl bg-white px-4 py-2.5 font-medium leading-snug shadow-sm transition hover:shadow-md"><input type="checkbox" class="h-6 w-6 shrink-0 accent-brand" data-check="{k}" data-tip="{html.escape(t, quote=True)}"{" checked" if k in ("photo", "banner") else ""} />{l}</label></li>' for k, l, t in _CHECKS)
LINKEDIN_TOOL = section("How strong is", "your profile?", "Tick what you already have and watch the profile come together.", f'''            <div class="mt-9 grid gap-8 lg:grid-cols-2 lg:gap-12" data-profile>
              <ul class="space-y-2.5">{_boxes}</ul>
              <div class="flex flex-col rounded-3xl bg-white p-5 shadow-[0_30px_70px_-40px_rgba(85,77,241,.6)] sm:p-7">
                <div aria-hidden="true">
                  <span class="part flex h-24 items-start justify-end sm:items-end rounded-2xl bg-gradient-to-r from-brand to-sky p-3 text-sm font-semibold text-white" data-part="banner">We help B2B teams win clients</span>
                  <span class="part relative -mt-9 ml-4 flex h-[72px] w-[72px] items-center justify-center rounded-full bg-brand-soft text-brand ring-4 ring-white" data-part="photo">{ic(PERSON, 32)}</span>
                  <span class="part mt-3 block text-lg font-semibold leading-snug is-off" data-part="headline">Helping B2B teams win their next 10 clients</span>
                  <span class="part mt-3 block space-y-2 is-off" data-part="about">{bar(96)}{bar(88)}{bar(60, LILAC)}</span>
                  <span class="mt-4 grid grid-cols-2 gap-3"><span class="part flex h-14 items-center justify-center gap-2 rounded-xl bg-brand text-sm font-semibold text-white is-off" data-part="featured">{ic(CALENDAR, 17)}Book a call</span><span class="part flex h-14 items-center justify-center gap-2 rounded-xl bg-sky-soft text-sm font-semibold text-sky-dark is-off" data-part="posts">{ic(PEN, 17)}Latest post</span></span>
                </div>
                <div class="mt-6 border-t border-line pt-5" aria-live="polite">
                  <p class="text-2xl font-semibold tracking-tight"><span class="text-brand" data-score>2</span> of 6 in place</p>
                  <p class="mt-2 leading-relaxed text-muted"><span class="font-semibold text-ink" data-next>Next step:</span> <span data-tip-out>{_CHECKS[2][2]}</span></p>
                </div>
              </div>
            </div>''', name="PROFILE CHECK")


# ================= ACCOUNT-BASED MARKETING =================
_NODES = [(70, 62, "CTO", 2), (330, 62, "Finance", 2), (52, 190, "Head of IT", 3), (348, 190, "Operations", 3), (200, 268, "Innovation", 3)]
_lines = "".join(f'<path d="M200 142 {x} {y}" stroke="#A9A4F7" stroke-width="2" stroke-dasharray="5 6" class="flow" data-at="{s}"/>' for x, y, _, s in _NODES)
_people = "".join(f'<g data-at="{s}"><circle cx="{x}" cy="{y}" r="25" fill="#fff" stroke="#DCDBF3" stroke-width="2"/><g transform="translate({x - 12} {y - 12})" fill="none" stroke="{"#554DF1" if i % 2 == 0 else "#0070AD"}" stroke-width="2" stroke-linecap="round">{PERSON}</g><text x="{x}" y="{y + 44}" text-anchor="middle" font-size="15" font-weight="600" fill="#0A0A0F">{n}</text></g>' for i, (x, y, n, s) in enumerate(_NODES))
_chips = "".join(f'<span class="flex flex-1 items-center justify-center gap-1.5 rounded-full bg-white py-2.5 text-sm font-semibold shadow-sm sm:gap-2" data-at="{s}"><span class="text-brand">{ic(p, 18)}</span>{l}</span>' for p, l, s in ((LINKEDIN, "LinkedIn", 4), (EMAIL, "Email", 5), (LETTER, "Mail", 6)))
ABM_MAP = f'''<svg viewBox="0 0 400 320" class="w-full" font-family="Inter, sans-serif">
              {_lines}
              <circle cx="200" cy="142" r="62" fill="#554DF1" opacity=".12" class="pulse"/>
              <circle cx="200" cy="142" r="46" fill="#554DF1"/>
              <g transform="translate(182 124) scale(1.5)" fill="none" stroke="#fff" stroke-width="1.700" stroke-linecap="round" stroke-linejoin="round">{BUILDING}</g>
              <text x="200" y="28" text-anchor="middle" font-size="16" font-weight="600" fill="#0A0A0F">Your dream client</text>
              {_people}
            </svg>'''
ABM_HERO = frame("one target company, the people who decide inside it, and LinkedIn, email and physical mail reaching each of them", 7, f'''
            {ABM_MAP}
            <div class="mt-3 flex gap-2">{_chips}</div>''', ("Head of IT replied", "New conversation", CHAT))

ABM_ART = [
    '<div class="w-full max-w-[250px] space-y-2">' + "".join(f'<p class="flex items-center gap-3 rounded-2xl bg-white p-2.5 text-sm font-semibold {"shadow-sm" if ok else "opacity-60"}"><span class="flex h-8 w-8 items-center justify-center rounded-lg {"bg-brand-soft text-brand" if ok else "bg-line text-muted"}">{ic(BUILDING, 17)}</span>{n}<span class="ml-auto rounded-full px-2.5 py-1 text-xs {c}">{t}</span></p>' for n, t, c, ok in (("Company A", "Strong fit", "bg-brand text-white", 1), ("Company B", "Good fit", "bg-brand-soft text-brand", 1), ("Company C", "Not now", "bg-line text-muted", 0))) + '</div>',
    '<div class="w-full max-w-[250px] space-y-2">' + "".join(f'<p class="flex items-center gap-2.5 rounded-full bg-white py-1.5 pl-1.5 pr-4 text-sm font-medium shadow-sm">{disc(PERSON, c, "h-7 w-7", 14)}{r}<span class="ml-auto text-xs text-muted">{w}</span></p>' for r, w, c in (("Finance", "Cost", "bg-brand text-white"), ("IT", "Security", "bg-sky text-white"), ("Operations", "Time saved", "bg-brand text-white"), ("Daily users", "Ease of use", "bg-sky text-white"))) + '</div>',
    '<div class="flex h-[164px] w-full max-w-[250px] items-end gap-2">' + "".join(f'<span class="flex flex-1 items-start justify-center rounded-xl pt-3 text-center text-xs font-semibold leading-tight {c}" style="height:{h}%">{t}</span>' for t, h, c in (("Seen", 34, "bg-white text-muted"), ("Helped", 56, "bg-[#DCDBF3] text-ink"), ("Trusted", 78, "bg-[#8F89FF] text-ink"), ("Ready", 100, "bg-brand text-white"))) + '</div>',
]

_MSG = {
    "it": {"linkedin": "Hi Alex, I saw you're moving your warehouses to one system. How are you handling the older sites?",
           "email": "Hi Alex, most IT teams we speak to worry about downtime when they connect older sites. Here's a one-page checklist that helps you plan the switch.",
           "mail": "Alex, thank you for the good conversation about your older sites. Here's a printed copy of the checklist for your team."},
    "finance": {"linkedin": "Hi Maria, I read that you're opening two new sites. Is keeping running costs predictable part of your plan this year?",
                "email": "Hi Maria, when a company opens new sites, software costs often grow faster than planned. Here's a simple way to compare the total cost over three years.",
                "mail": "Maria, here's the cost comparison we talked about, on paper, so it's easy to take into your next budget meeting."},
    "operations": {"linkedin": "Hi Sam, I liked your post about busy season. What slows your team down the most when orders peak?",
                   "email": "Hi Sam, you mentioned that peak weeks are the hardest. Here are three small changes that save time at packing, without new equipment.",
                   "mail": "Sam, I hope busy season went well. Here's a one-page guide your team can pin up at the packing desk."},
}
_LABEL = {"linkedin": "LinkedIn message", "email": "Email", "mail": "Handwritten note"}
_msg_json = html.escape(json.dumps(_MSG), quote=True)
ABM_TOOL = section("One company,", "three different messages", "Everyone in a buying team cares about something else. Pick a person and a channel to see how the message changes.", f'''            <div class="mt-9 grid gap-8 lg:grid-cols-[1fr_1.2fr] lg:items-center lg:gap-14" data-messages="{_msg_json}">
              <div class="space-y-7">
                <div role="group" aria-label="Who are we writing to?"><p class="mb-3 font-semibold">Who are we writing to?</p>{pick("role", [("it", "Head of IT", ""), ("finance", "Finance Director", ""), ("operations", "Operations Manager", "")])}</div>
                <div role="group" aria-label="Which channel?"><p class="mb-3 font-semibold">Which channel?</p>{pick("channel", [("linkedin", "LinkedIn", LINKEDIN), ("email", "Email", EMAIL), ("mail", "Physical mail", LETTER)])}</div>
              </div>
              <div class="msg-card rounded-3xl bg-white p-6 shadow-[0_30px_70px_-40px_rgba(85,77,241,.6)] sm:p-9" data-msg-card="linkedin" aria-live="polite">
                <p class="flex items-center gap-2 text-sm font-semibold text-brand"><span class="h-2 w-2 rounded-full bg-brand"></span><span data-msg-label>{_LABEL["linkedin"]}</span></p>
                <p class="msg-text mt-4 min-h-[168px] pb-5 text-xl leading-relaxed sm:min-h-[150px]" data-msg-text>{html.escape(_MSG["it"]["linkedin"], quote=False)}</p>
                <p class="border-t border-line pt-4 text-sm text-muted">Example messages with made-up names, to show the idea.</p>
              </div>
            </div>''', name="MESSAGE EXAMPLES")


# ================= OUTBOUND =================
def _prospect(role, where, ok, step):
    mark = disc(TICK, "bg-brand text-white", "h-7 w-7", 14) if ok else disc(CROSS, "bg-line text-muted", "h-7 w-7", 13)
    return f'''<div class="flex items-center gap-3 border-b border-line py-3 last:border-0 {"" if ok else "text-muted"}">{disc(PERSON, "bg-brand-soft text-brand" if ok else "bg-surface text-muted", "h-9 w-9", 16)}<span class="min-w-0 leading-tight"><span class="block truncate text-sm font-semibold {"" if ok else "line-through"}">{role}</span><span class="mt-0.5 block truncate text-xs text-muted">{where}</span></span><span class="ml-auto" data-at="{step}">{mark}</span></div>'''


OUTBOUND_HERO = frame("a list of prospects is checked, the right people get a personal email, one replies and a meeting is booked", 6, f'''
            <div class="rounded-3xl bg-white px-5 py-2 shadow-[0_24px_50px_-28px_rgba(85,77,241,.55)]">
              {_prospect("Operations Director", "Logistics company, opening a new depot", 1, 2)}
              {_prospect("Marketing student", "Not a buyer", 0, 2)}
              {_prospect("Head of Sales", "Software company, hiring a sales team", 1, 3)}
            </div>
            <div class="mt-4 rounded-2xl bg-white/85 p-4" data-at="4"><span class="flex items-center gap-2 text-xs font-semibold text-brand">{ic(EMAIL, 16)}To: Operations Director</span><span class="mt-2 block text-sm font-semibold">A question about your new depot</span><span class="mt-3 block space-y-2">{bar(92)}{bar(64)}</span></div>
            <p class="mt-3 w-fit max-w-[88%] rounded-2xl rounded-bl-md bg-brand px-4 py-2.5 text-sm text-white" data-at="5">Good timing. Can we talk next week?</p>''', ("New meeting", "Added to your calendar", CALENDAR))

OUTBOUND_ART = [
    '<div class="flex w-full max-w-[250px] flex-col items-center gap-2 text-sm font-semibold">' + "".join(f'<span class="flex h-11 items-center justify-center rounded-xl {c}" style="width:{w}%">{t}</span>' for t, w, c in (("Your whole market", 100, "bg-white text-muted"), ("Right companies", 80, "bg-[#C9C6FA] text-ink"), ("Ready to buy", 58, "bg-brand text-white"))) + '</div>',
    '<div class="relative w-full max-w-[250px] space-y-2.5"><span class="absolute bottom-6 left-[19px] top-6 w-0.5 bg-[#BDB9F8]"></span>' + "".join(f'<p class="relative flex items-center gap-3 text-sm font-semibold">{disc(p, c)}<span class="flex flex-1 items-center justify-between rounded-xl bg-white px-3.5 py-2.5 shadow-sm">{t}<span class="text-xs font-medium text-muted">{d}</span></span></p>' for p, t, d, c in ((EMAIL, "Email", "First", "bg-brand text-white"), (LINKEDIN, "LinkedIn", "Next", "bg-sky text-white"), (EMAIL, "Follow-up", "Then", "bg-brand text-white"))) + '</div>',
    '<div class="grid w-full max-w-[260px] grid-cols-3 gap-2">' + "".join(f'<span class="flex h-[150px] flex-col gap-2 rounded-xl bg-white/70 p-2 text-center text-xs font-semibold">{t}{"".join(f"<span class=&quot;block h-7 rounded-lg {c}&quot;></span>".replace("&quot;", chr(34)) for _ in range(n))}</span>' for t, n, c in (("Replied", 3, "bg-white shadow-sm"), ("Meeting", 2, "bg-[#C9C6FA]"), ("Pipeline", 1, "bg-brand"))) + '</div>',
]

OUTBOUND_TOOL = section("What could outbound", "bring you?", "Move the sliders to match your business.", f'''            <div class="mt-8 grid gap-10 lg:grid-cols-2 lg:gap-16" data-outbound>
              <div class="space-y-8">
{slider("people", "People contacted a month", 200, 5000, 100, 1000, "1,000")}
{slider("reply", "People who reply", 1, 10, 0.5, 4, "4%")}
{slider("meet", "Replies that become meetings", 5, 50, 5, 25, "25%")}
{slider("deal", "Average value of a new client", 1000, 50000, 1000, 10000, "$10,000")}
              </div>
              <div class="flex flex-col rounded-3xl bg-white p-6 text-ink sm:p-9">
                <p class="text-muted">Estimated meetings a month</p>
                <p class="mt-1 text-6xl font-semibold tracking-[-0.04em] text-brand sm:text-7xl" data-out="meetings">10</p>
                <div class="mt-7 space-y-2.5">
                  <div class="funnel bg-brand-soft" data-funnel="people" style="--w:100%"><span>Contacted</span><strong data-out="f-people">1,000</strong></div>
                  <div class="funnel bg-[#C9C6FA]" data-funnel="replies" style="--w:78%"><span>Replies</span><strong data-out="replies">40</strong></div>
                  <div class="funnel bg-brand text-white" data-funnel="meetings" style="--w:58%"><span>Meetings</span><strong data-out="f-meetings">10</strong></div>
                </div>
                <p class="mt-5 rounded-2xl bg-surface p-4 leading-relaxed" data-out="value">If every meeting became a real opportunity, that would be about $100,000 in potential pipeline a month.</p>
                <p class="mt-auto pt-5 text-sm leading-relaxed text-muted">An estimate based on the numbers you choose, not a promise of results.</p>
              </div>
            </div>''', dark=True, name="CALCULATOR")


# ================= SOCIAL =================
SOCIAL_HERO = frame("posts for LinkedIn, Instagram and Facebook go live, people react and a new enquiry arrives", 5, f'''
            <div class="relative h-[340px] sm:h-[370px]">
              <div class="absolute left-0 top-0 w-[66%] -rotate-3 rounded-3xl bg-white p-4 shadow-[0_24px_50px_-28px_rgba(85,77,241,.55)]" data-at="2"><span class="flex items-center gap-2 text-xs font-semibold text-brand">{ic(LINKEDIN, 18)}LinkedIn</span><span class="mt-3 block max-w-[66%] font-semibold leading-snug">What we learned from our first year</span><span class="mt-3 block space-y-2">{bar(95)}{bar(80)}{bar(55)}</span></div>
              <div class="absolute bottom-0 left-[4%] w-[52%] rotate-2 rounded-3xl bg-white p-3 shadow-[0_24px_50px_-28px_rgba(85,77,241,.55)]" data-at="3"><span class="flex items-center gap-2 text-xs font-semibold text-sky-dark">{ic(FACEBOOK, 17)}Facebook</span><span class="mt-3 grid grid-cols-3 gap-1.5"><span class="h-16 rounded-lg bg-sky-soft"></span><span class="h-16 rounded-lg bg-[#A9D9F5]"></span><span class="h-16 rounded-lg bg-sky"></span></span><span class="mt-3 block">{bar(75)}</span></div>
              <div class="absolute right-0 top-[52px] w-[50%] rotate-3 overflow-hidden rounded-3xl bg-white p-2.5 shadow-[0_30px_60px_-26px_rgba(85,77,241,.75)]"><span class="relative flex h-[190px] items-center justify-center rounded-2xl bg-gradient-to-br from-brand via-[#8F89FF] to-sky"><span class="flex h-14 w-14 items-center justify-center rounded-full bg-white/90 pl-1 text-brand">{ic(PLAY, 24)}</span><span class="absolute left-3 top-3 flex items-center gap-1.5 text-xs font-semibold text-white">{ic(INSTAGRAM, 17)}Reel</span></span><span class="flex items-center gap-3 px-1.5 pb-1 pt-3 text-brand">{ic(HEART, 20)}{ic(CHAT, 19)}</span></div>
              <span class="float-heart right-[8%] top-[20px]" data-at="4">{ic(HEART, 20)}</span><span class="float-heart float-heart--2 right-[38%] top-[4px]" data-at="4">{ic(HEART, 16)}</span><span class="float-heart float-heart--3 right-[46%] top-[190px]" data-at="4">{ic(HEART, 18)}</span>
            </div>''', ("New message", "\"Can you send prices?\"", CHAT))

SOCIAL_ART = [
    '<div class="w-full max-w-[250px] rounded-2xl bg-white p-4 text-sm font-medium shadow-[0_18px_40px_-22px_rgba(10,10,15,.45)]">' + "".join(f'<p class="flex items-center justify-between gap-3 border-b border-line py-2.5 last:border-0">{t}<span class="rounded-full px-2.5 py-1 text-xs font-semibold {c}">{s}</span></p>' for t, s, c in (("How-to videos", "Common", "bg-line text-muted"), ("Customer stories", "Rare", "bg-brand-soft text-brand"), ("Behind the scenes", "Your gap", "bg-brand text-white"))) + '</div>',
    f'''<div class="flex w-full max-w-[260px] items-end justify-center gap-2.5"><span class="flex h-[104px] flex-1 flex-col justify-between rounded-2xl bg-white p-3 shadow-sm"><span class="space-y-1.5">{bar(100)}{bar(70)}</span><span class="text-xs font-semibold">Post</span></span><span class="flex h-[128px] flex-1 flex-col justify-between rounded-2xl bg-white p-3 shadow-sm"><span class="flex gap-1"><span class="h-14 w-3/4 rounded-lg bg-sky"></span><span class="h-14 w-1/4 rounded-lg bg-sky-soft"></span></span><span class="text-xs font-semibold">Carousel</span></span><span class="flex h-[156px] flex-1 flex-col justify-between rounded-2xl bg-gradient-to-b from-brand to-[#8F89FF] p-3 text-white shadow-sm"><span class="flex justify-center pt-7">{ic(PLAY, 26)}</span><span class="text-xs font-semibold">Reel</span></span></div>''',
    f'''<div class="w-full max-w-[250px] {WHITE}"><span class="flex items-center justify-between text-sm font-semibold">Weekly report<span class="text-brand">{ic(GROW, 18)}</span></span><svg viewBox="0 0 220 84" class="mt-3 w-full"><path d="M4 74C36 70 48 58 76 60s44-22 70-22 36-24 70-30V84H4z" fill="#EEEDFE"/><path d="M4 74C36 70 48 58 76 60s44-22 70-22 36-24 70-30" fill="none" stroke="#554DF1" stroke-width="4" stroke-linecap="round"/><circle cx="214" cy="9" r="5" fill="#0091E0"/></svg><span class="mt-3 flex gap-2 text-xs font-medium text-muted"><span class="rounded-full bg-surface px-2.5 py-1">Reach</span><span class="rounded-full bg-surface px-2.5 py-1">Followers</span><span class="rounded-full bg-surface px-2.5 py-1">Leads</span></span></div>''',
]

_DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
_DEMO = {0: ("li", "Post"), 1: ("ig", "Reel"), 2: ("li", "Carousel"), 3: ("ig", "Story"), 4: ("li", "Lead magnet")}
_PI = {"li": LINKEDIN, "ig": INSTAGRAM, "fb": FACEBOOK}


def _day(i, d):
    tile = f'<span class="cal-tile cal-{_DEMO[i][0]}">{ic(_PI[_DEMO[i][0]], 20)}<span class="cal-label">{_DEMO[i][1]}</span></span>' if i in _DEMO else ""
    return f'<li class="min-w-0"><span class="block text-center text-sm font-medium text-muted">{d}</span><span class="cal-slot" data-day="{i}">{tile}</span></li>'


def _toggle(k, l, on):
    return f'<button type="button" class="pick" aria-pressed="{"true" if on else "false"}" data-platform="{k}">{ic(_PI[k], 18)}{l}</button>'


SOCIAL_TOOL = section("Plan your", "week of content", "Choose your platforms and how often you'd like to post, and see what a week could look like.", f'''            <div class="mt-9" data-calendar>
              <div class="grid gap-6 lg:grid-cols-2 lg:items-end lg:gap-14">
                <div role="group" aria-label="Platforms"><p class="mb-3 font-semibold">Platforms</p><div class="flex flex-wrap gap-2">{_toggle("li", "LinkedIn", 1)}{_toggle("ig", "Instagram", 1)}{_toggle("fb", "Facebook", 0)}</div></div>
{slider("posts", "Posts a week", 2, 7, 1, 5, "5", light=True)}
              </div>
              <div class="mt-7 rounded-3xl bg-white p-3 shadow-[0_30px_70px_-40px_rgba(85,77,241,.6)] sm:p-7">
                <ol class="grid grid-cols-7 gap-1.5 sm:gap-3">{"".join(_day(i, d) for i, d in enumerate(_DAYS))}</ol>
                <p class="mt-5 px-1 text-lg" aria-live="polite"><span class="font-semibold" data-out="cal">About 22 posts a month across 2 platforms.</span> <span class="text-muted">We plan, create and publish them. You approve.</span></p>
              </div>
            </div>''', name="CONTENT PLANNER")


# ================= WEBSITE =================
WEBSITE_HERO = frame("a website takes shape step by step, from a plain outline to a finished page that goes live", 6, f'''
            <div class="overflow-hidden rounded-3xl bg-white shadow-[0_24px_50px_-28px_rgba(85,77,241,.55)]">
              <div class="flex items-center gap-3 border-b border-line bg-surface px-4 py-3"><span class="flex gap-1.5"><span class="h-2.5 w-2.5 rounded-full bg-[#CFCDEB]"></span><span class="h-2.5 w-2.5 rounded-full bg-[#CFCDEB]"></span><span class="h-2.5 w-2.5 rounded-full bg-[#CFCDEB]"></span></span><span class="flex-1 rounded-md bg-white py-1 text-center text-xs text-muted">yourbusiness.com</span></div>
              <div class="p-5 sm:p-6">
                <div class="build flex h-8 items-center"><span class="flex h-full w-full bg-white items-center gap-2 text-sm font-semibold" data-at="2"><span class="h-6 w-6 rounded-lg bg-gradient-to-br from-brand to-sky"></span>Your brand<span class="ml-auto h-7 rounded-full bg-ink px-3 text-xs leading-7 text-white">Contact</span></span></div>
                <div class="mt-4 grid grid-cols-[1.15fr_1fr] gap-4">
                  <div>
                    <div class="build h-[84px] sm:h-[96px]"><span class="block h-full bg-white text-xl font-semibold leading-tight tracking-tight sm:text-2xl" data-at="3">Say what you do in one {SERIF}clear line</span></span></div>
                    <div class="build mt-3 h-10 w-28 rounded-full"><span class="flex h-10 items-center justify-center rounded-full bg-brand text-sm font-semibold text-white" data-at="4">Book a call</span></div>
                  </div>
                  <div class="build min-h-[136px]"><span class="flex h-full min-h-[136px] items-center justify-center rounded-2xl bg-gradient-to-br from-brand via-[#8F89FF] to-sky text-white" data-at="4">{ic(GROW, 44, 1.6)}</span></div>
                </div>
                <div class="mt-4 grid grid-cols-3 gap-3">{"".join(f'<div class="build h-16"><span class="flex h-16 items-center justify-center rounded-2xl {c}" data-at="5">{ic(p, 22)}</span></div>' for p, c in ((TARGET, "bg-brand-soft text-brand"), (CHAT, "bg-sky-soft text-sky-dark"), (CHART, "bg-brand-soft text-brand")))}</div>
              </div>
            </div>''', ("All done", "Your website is live", ROCKET))

WEBSITE_ART = [
    '<div class="w-full max-w-[250px] space-y-2">' + "".join(f'<p class="flex items-center gap-3 rounded-xl p-3 text-sm font-semibold shadow-sm {c}"><span class="font-serif text-lg font-normal italic">{n}</span>{t}</p>' for n, t, c in ((1, "A clear promise", "bg-brand text-white"), (2, "Proof you can deliver", "bg-white"), (3, "One easy next step", "bg-white"))) + '</div>',
    f'''<div class="relative h-[170px] w-full max-w-[260px]"><div class="absolute left-0 top-1 w-[88%] rounded-2xl bg-white p-2.5 shadow-[0_18px_40px_-20px_rgba(10,10,15,.45)]"><span class="block h-20 rounded-xl bg-gradient-to-br from-brand to-sky"></span><span class="mt-2.5 grid grid-cols-3 gap-2"><span class="h-9 rounded-lg bg-brand-soft"></span><span class="h-9 rounded-lg bg-sky-soft"></span><span class="h-9 rounded-lg bg-brand-soft"></span></span></div><div class="absolute bottom-0 right-0 w-[72px] rounded-[18px] bg-ink p-1.5 shadow-xl"><span class="block h-[118px] rounded-[13px] bg-white p-1.5"><span class="block h-12 rounded-lg bg-gradient-to-br from-brand to-sky"></span><span class="mt-2 block space-y-1.5">{bar(100)}{bar(70)}</span><span class="mt-2.5 block h-5 rounded-full bg-brand"></span></span></div></div>''',
    '<div class="w-full max-w-[250px] space-y-2">' + "".join(f'<p class="flex items-center gap-3 rounded-full bg-white py-1.5 pl-1.5 pr-4 text-sm font-medium shadow-sm">{disc(p, "bg-brand-soft text-brand", "h-8 w-8", 16)}{t}<span class="ml-auto text-brand">{ic(TICK, 16, 3)}</span></p>' for p, t in ((SEARCH, "Found on Google"), (CHART, "Analytics"), (CALENDAR, "Booking calendar"), (CHAT, "Contact form"))) + '</div>',
]

WEBSITE_TOOL = section("Drag to see", "the difference", "The same business, with an outdated website and a clear one. Which would you contact?", f'''            <div class="ba mt-9" data-compare style="--pos:50%">
              <div class="ba-old" aria-hidden="true">
                <p class="bg-[#24476B] p-3 text-center text-lg font-bold text-white sm:text-2xl">*** WELCOME TO OUR WEBSITE ***</p>
                <p class="border-b border-[#9AA] bg-[#D5DDE5] p-2 text-center text-xs text-[#1A3FA0] underline sm:text-sm">Home | About | Services | News | Links | Contact</p>
                <div class="grid grid-cols-[1fr_2fr] gap-4 p-4 sm:p-6">
                  <div class="space-y-2 text-xs text-[#1A3FA0] underline sm:text-sm"><p>Our history</p><p>Our mission</p><p>Our values</p><p>Download brochure</p><p>Useful links</p></div>
                  <div class="text-sm leading-snug text-[#333] sm:text-base"><p class="text-lg font-bold sm:text-xl">About our company</p><p class="mt-2">We are a leading provider of high quality solutions and services for all of your needs. We are committed to excellence and customer satisfaction in everything that we do, and we offer a wide range of solutions for businesses of all sizes.</p><p class="mt-3 hidden sm:block">Please feel free to browse our website, and do not hesitate to contact us should you require any further information about our solutions.</p><p class="mt-4 inline-block border-2 border-[#888] bg-[#DDD] px-3 py-1 text-sm">Click here</p></div>
                </div>
              </div>
              <div class="ba-new" aria-hidden="true">
                <div class="flex items-center gap-2 p-4 font-semibold sm:px-8 sm:py-5"><span class="h-7 w-7 rounded-lg bg-gradient-to-br from-brand to-sky"></span>Your brand<span class="ml-auto rounded-full bg-ink px-4 py-2 text-sm text-white">Get a quote</span></div>
                <div class="grid gap-6 p-4 sm:grid-cols-2 sm:items-center sm:gap-12 sm:px-8 sm:py-6">
                  <div class="ml-auto w-[46%] sm:order-last sm:ml-0 sm:w-auto"><p class="text-2xl font-semibold leading-tight tracking-tight sm:text-4xl">Office cleaning your team will {SERIF}notice</span></p><p class="mt-3 hidden text-muted sm:block">Reliable cleaners, clear prices and one person to call.</p><p class="mt-5 inline-flex h-11 items-center rounded-full bg-brand px-5 text-sm font-semibold text-white">Get a quote</p></div>
                  <div class="flex h-28 items-center justify-center rounded-3xl bg-gradient-to-br from-brand via-[#8F89FF] to-sky text-white sm:h-56">{ic('<path d="M12 3l2 6 6 3-6 3-2 6-2-6-6-3 6-3z"/>', 60, 1.4)}</div>
                </div>
              </div>
              <span class="ba-tag left-3" aria-hidden="true">Before</span><span class="ba-tag right-3 !bg-brand" aria-hidden="true">After</span>
              <span class="ba-line" aria-hidden="true"><span class="ba-handle">{ic('<path d="m8 7-5 5 5 5M16 7l5 5-5 5"/>', 22, 2.4)}</span></span>
              <input type="range" min="4" max="96" value="50" class="ba-range" aria-label="Compare the outdated website with the new one" data-compare-in />
            </div>
            <p class="mt-4 text-sm text-muted">An illustration with a made-up business. You'll find our real client websites further down.</p>''', name="BEFORE AND AFTER")
