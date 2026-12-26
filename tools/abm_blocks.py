"""Chili Group case study for the account-based marketing page (see build_services.py).

Styles: "Campaign case study" in assets/site.css. The scroll-in effect uses [data-bars] in assets/site.js.
"""

_SERIF = '<span class="font-serif font-normal italic">'
_ARROW = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg>'


def _icon(path, size=20):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{path}</svg>'


_LINKEDIN = '<rect x="3" y="3" width="18" height="18" rx="4"/><path d="M8 11v5M8 8v.01M12 16v-5M16 16v-3a2 2 0 0 0-4 0"/>'
_EMAIL = '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="m4 7 8 6 8-6"/>'
_MAIL = '<path d="M4 10v9h16v-9l-8-6z"/><path d="m4 10 8 5 8-5"/>'

_RATES = [("LinkedIn reply rate", 20), ("Email open rate", 45), ("Email reply rate", 6)]
_SIGNALS = ["New head of IT or CTO", "Hiring for cloud or security roles", "Opening new sites",
            "Moving systems to the cloud", "New compliance requirements"]
_ROLES = ["Chief Technology Officer", "Head of IT", "Director of IT & Innovation", "Director of Technology"]
_CHANNELS = [(_LINKEDIN, "LinkedIn", "Personal requests and messages"),
             (_EMAIL, "Email", "Written for each person"),
             (_MAIL, "Physical mail", "The final, physical touch")]


def _rate(label, value):
    return f'''              <div>
                <dt class="text-muted">{label}</dt>
                <dd class="mt-2 flex items-center gap-4"><span class="block h-3 flex-1 overflow-hidden rounded-full bg-brand-soft" aria-hidden="true"><span class="rate-bar block h-full rounded-full bg-gradient-to-r from-brand to-sky" style="--w:{value}%"></span></span><span class="w-16 text-right text-2xl font-semibold tracking-tight">{value}%</span></dd>
              </div>'''


def _step(n, title, text, art):
    return f'''          <li class="flex flex-col rounded-3xl border border-line bg-white p-6 sm:p-8 lg:p-5 xl:p-8">
            {art}
            <h4 class="mt-7 flex items-baseline gap-3 text-xl font-semibold tracking-tight"><span class="font-serif text-2xl font-normal italic text-brand">{n}</span>{title}</h4>
            <p class="mt-3 leading-relaxed text-muted">{text}</p>
          </li>'''


_DOTS = "".join(f'<span class="abm-dot aspect-square rounded-md {"bg-sky" if i % 7 == 3 else "bg-brand"}" style="--d:{i * 18}ms"></span>' for i in range(50))
_ART_ACCOUNTS = f'<div class="flex min-h-[230px] flex-col justify-center rounded-2xl bg-gradient-to-br from-brand-soft to-sky-soft p-6" aria-hidden="true"><div class="mx-auto grid w-full max-w-[260px] grid-cols-10 gap-1.5">{_DOTS}</div><p class="mt-5 text-center text-sm font-semibold">50 companies</p></div>'
_PERSON = '<circle cx="12" cy="8" r="4"/><path d="M5 20a7 7 0 0 1 14 0"/>'


def _person(role):
    return f'''<span class="flex items-center gap-2.5 rounded-full bg-white py-1.5 pl-1.5 pr-4 text-sm font-medium shadow-sm"><span class="flex h-7 w-7 shrink-0 items-center justify-center rounded-full bg-brand text-white">{_icon(_PERSON, 15)}</span>{role.replace("&", "&amp;")}</span>'''


def _channel(icon, name, note):
    return f'''<span class="flex items-center gap-3 rounded-2xl bg-white p-2.5 shadow-sm"><span class="flex h-9 w-9 shrink-0 items-center justify-center rounded-xl bg-brand text-white">{_icon(icon, 18)}</span><span class="leading-tight"><span class="block text-sm font-semibold">{name}</span><span class="mt-0.5 block text-xs text-muted">{note}</span></span></span>'''


_ART_PEOPLE = f'''<div class="flex min-h-[230px] flex-col items-center justify-center rounded-2xl bg-gradient-to-br from-sky-soft to-brand-soft p-5 lg:p-3 xl:p-5"><span class="flex flex-col gap-2">{"".join(_person(r) for r in _ROLES)}</span></div>'''
_ART_CHANNELS = f'''<div class="flex min-h-[230px] flex-col items-center justify-center rounded-2xl bg-gradient-to-br from-brand-soft to-[#F6E9FB] p-5 lg:p-3 xl:p-5"><span class="flex w-full max-w-[270px] flex-col gap-2">{"".join(_channel(*c) for c in _CHANNELS)}</span></div>'''
_CHIPS = "".join(f'<li class="rounded-full bg-white px-4 py-2 text-sm font-medium ring-1 ring-line">{s}</li>' for s in _SIGNALS)

CHILI_GROUP = f'''
    <!-- ============ CASE STUDY ============ -->
    <section id="case-study" class="py-16 sm:py-28">
      <div class="mx-auto max-w-site px-4 sm:px-6 lg:px-8">
        <h2 class="text-4xl font-semibold tracking-[-0.03em] sm:text-5xl">Case {_SERIF}study</span></h2>
        <div class="mt-12 grid gap-10 rounded-[32px] bg-gradient-to-br from-brand-soft via-surface to-sky-soft p-5 pt-8 sm:p-12 lg:grid-cols-2 lg:items-center lg:gap-14">
          <div>
            <img src="../assets/logos/chili-group.webp" alt="Chili Group" width="157" height="111" class="h-16 w-auto" loading="lazy" />
            <h3 class="mt-6 text-2xl font-semibold tracking-tight sm:text-3xl">How Chili Group won 3 leads from a list of 50 companies</h3>
            <p class="mt-4 text-lg leading-relaxed text-muted">Chili Group is a technology company in Mexico City, working in cloud, systems integration, data and marketing. The people who buy these services are senior, busy and hard to reach. So we chose 50 companies, found the right people in each one and wrote to them individually.</p>
            <a href="https://www.chiligroup.mx/" target="_blank" rel="noopener" class="mt-5 inline-flex min-h-[44px] items-center gap-2 font-medium text-brand underline-offset-4 hover:underline">Visit their website<span aria-hidden="true">{_ARROW}</span></a>
          </div>
          <div class="rounded-3xl bg-white p-6 shadow-[0_30px_70px_-40px_rgba(85,77,241,.6)] sm:p-9" data-bars>
            <p class="font-semibold">The first 3 months</p>
            <dl class="mt-5 grid grid-cols-2 gap-3">
              <div class="flex flex-col-reverse justify-end rounded-2xl bg-ink p-5 text-white"><dt class="mt-1 text-sm text-white/75">leads</dt><dd class="text-4xl font-semibold tracking-tight sm:text-5xl">3</dd></div>
              <div class="flex flex-col-reverse justify-end rounded-2xl bg-brand p-5 text-white"><dt class="mt-1 text-sm text-white/85">in revenue, approx.</dt><dd class="text-4xl font-semibold tracking-tight sm:text-5xl">$40K</dd></div>
            </dl>
            <dl class="mt-7 space-y-5">
{"".join(_rate(*r) for r in _RATES)}
            </dl>
          </div>
        </div>

        <h3 class="mt-16 text-2xl font-semibold tracking-tight sm:text-3xl">How we did it</h3>
        <ol class="mt-8 grid gap-5 lg:grid-cols-3" data-bars>
{_step(1, "Pick 50 companies", "We built a targeted list and qualified each company on signals that suggest it may need help soon.", _ART_ACCOUNTS)}
{_step(2, "Find who decides", "We mapped 5 to 10 decision-makers in each company, mainly senior technology leaders.", _ART_PEOPLE)}
{_step(3, "Reach them personally", "Every message was written for one person, across three channels that support each other.", _ART_CHANNELS)}
        </ol>
        <div class="mt-5 grid gap-5 lg:grid-cols-[1.6fr_1fr]">
          <div class="rounded-3xl bg-surface p-6 sm:p-8">
            <h4 class="font-semibold">Examples of signals we look for</h4>
            <ul class="mt-4 flex flex-wrap gap-2">{_CHIPS}</ul>
          </div>
          <div class="rounded-3xl bg-ink p-6 text-white sm:p-8">
            <h4 class="font-semibold">Why at least 3 months?</h4>
            <p class="mt-3 leading-relaxed text-white/75">There are many moving parts, and trust takes time. We recommend at least 3 months to see real results.</p>
          </div>
        </div>
      </div>
    </section>
'''
