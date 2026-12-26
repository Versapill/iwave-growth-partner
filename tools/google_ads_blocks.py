"""Visual blocks used only on the Google Ads service page (see build_services.py).

Styles: "Google Ads page" in assets/site.css. Behaviour: assets/google-ads.js.
"""

_TICK = '<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="m5 12 5 5L20 7"/></svg>'
_CROSS = '<svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round"><path d="M6 6l12 12M18 6 6 18"/></svg>'

# Example searches in the hero are changed by assets/google-ads.js; this is the first one.
HERO = f'''        <div class="ads-demo rise rise-3 relative rounded-[32px] bg-gradient-to-br from-brand-soft via-white to-sky-soft p-4 pb-16 ring-1 ring-line sm:p-7 sm:pb-20" role="img" aria-label="Illustration: someone searches Google, sees your ad, clicks it and becomes a lead" data-ads-demo>
          <div aria-hidden="true">
            <div class="flex h-14 items-center gap-3 rounded-full bg-white px-5 shadow-[0_12px_30px_-16px_rgba(10,10,15,.35)]">
              <svg class="shrink-0 text-brand" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.8-3.8"/></svg>
              <span class="truncate font-medium"><span data-ads-query>erp consultant for manufacturers</span><span class="ads-caret"></span></span>
            </div>
            <div class="ads-result relative mt-5 rounded-3xl bg-white p-5 shadow-[0_24px_50px_-26px_rgba(85,77,241,.55)] sm:p-6">
              <div class="flex items-center gap-3">
                <span class="flex h-10 w-10 items-center justify-center rounded-full bg-brand font-serif text-xl italic text-white">Y</span>
                <span class="leading-tight"><span class="block text-sm font-semibold">Your business</span><span class="mt-0.5 block text-xs text-muted">yourbusiness.com</span></span>
                <span class="ml-auto rounded-full bg-surface px-2.5 py-1 text-xs font-semibold">Sponsored</span>
              </div>
              <p class="mt-4 truncate text-lg font-semibold tracking-tight text-brand sm:text-xl" data-ads-title>ERP Consultants for Manufacturers</p>
              <p class="mt-1 truncate text-[15px] text-muted" data-ads-text>Talk to a specialist. Book a free consultation.</p>
              <svg class="ads-cursor" width="30" height="30" viewBox="0 0 24 24" fill="#0A0A0F" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"><path d="M5 3l5.5 16 2.4-6.6L19.5 10z"/></svg>
            </div>
            <div class="mt-4 space-y-3 rounded-3xl bg-white/60 p-5 sm:p-6">
              <span class="block h-2.5 w-2/5 rounded-full bg-[#DCDBF3]"></span><span class="block h-2 w-11/12 rounded-full bg-line"></span><span class="block h-2 w-3/4 rounded-full bg-line"></span>
            </div>
            <div class="ads-lead absolute bottom-5 right-4 flex items-center gap-3 rounded-2xl bg-ink py-3 pl-3 pr-5 text-white shadow-[0_24px_50px_-18px_rgba(10,10,15,.6)] sm:right-7">
              <span class="flex h-10 w-10 items-center justify-center rounded-xl bg-brand">{_TICK.replace('12" height="12"', '18" height="18"')}</span>
              <span class="leading-tight"><span class="block text-xs text-white/70">New lead</span><span class="mt-0.5 block font-semibold" data-ads-lead>Consultation booked</span></span>
            </div>
          </div>
        </div>'''


def _term(text, good):
    dot = f'<span class="flex h-6 w-6 shrink-0 items-center justify-center rounded-full {"bg-brand text-white" if good else "bg-line text-muted"}">{_TICK if good else _CROSS}</span>'
    return f'<li class="flex items-center gap-2.5 rounded-full bg-white py-1.5 pl-1.5 pr-4 text-sm {"font-medium shadow-sm" if good else "text-muted line-through opacity-80"}">{dot}{text}</li>'


# One illustration per card in the "3-part system" section, in the same order as the pillars.
PILLAR_ART = [
    f'''<ul class="flex flex-col items-start gap-2">{_term("payroll software for agencies", True)}{_term("payroll provider pricing", True)}{_term("what is payroll", False)}{_term("payroll jobs near me", False)}</ul>''',
    '''<div class="relative h-[152px] w-full max-w-[290px]">
              <div class="absolute left-0 top-0 w-[78%] -rotate-3 rounded-2xl bg-white/80 p-4"><span class="text-xs font-semibold text-muted">Ad A</span><span class="mt-2 block text-sm font-semibold text-muted">Payroll Services</span><span class="mt-2 block h-2 w-4/5 rounded-full bg-line"></span></div>
              <div class="absolute bottom-0 right-0 w-[88%] rotate-2 rounded-2xl bg-white p-4 shadow-[0_18px_40px_-20px_rgba(85,77,241,.7)]"><span class="flex items-center justify-between text-xs font-semibold"><span class="text-brand">Ad B</span><span class="rounded-full bg-brand px-2.5 py-1 text-white">Keeps running</span></span><span class="mt-2 block text-sm font-semibold">Payroll Built for Agencies</span><span class="mt-2 block h-2 w-11/12 rounded-full bg-[#DCDBF3]"></span></div>
            </div>''',
    f'''<div class="w-full max-w-[270px] rounded-2xl bg-white p-4 shadow-[0_18px_40px_-22px_rgba(10,10,15,.45)]">
              <span class="block text-sm font-semibold">Get your quote</span>
              <span class="mt-2.5 block h-7 rounded-lg bg-surface ring-1 ring-line"></span>
              <span class="mt-2 flex h-8 items-center justify-center rounded-lg bg-brand text-xs font-semibold text-white">Send request</span>
              <span class="mt-3 flex justify-between text-xs font-medium">{"".join(f'<span class="flex items-center gap-1.5"><span class="flex h-4 w-4 items-center justify-center rounded-full bg-brand-soft text-brand">{_TICK.replace(chr(34) + "12" + chr(34), chr(34) + "9" + chr(34))}</span>{x}</span>' for x in ("Calls", "Forms", "Bookings"))}</span>
            </div>''',
]


def _slider(key, label, lo, hi, step, value, shown):
    return f'''            <div>
              <div class="flex items-baseline justify-between gap-4"><label for="calc-{key}" class="text-white/80">{label}</label><output for="calc-{key}" class="text-xl font-semibold" data-calc-out="{key}">{shown}</output></div>
              <input id="calc-{key}" type="range" min="{lo}" max="{hi}" step="{step}" value="{value}" class="calc-range mt-2" data-calc="{key}" />
            </div>'''


CALCULATOR = f'''
    <!-- ============ CALCULATOR ============ -->
    <section class="pb-16 sm:pb-28">
      <div class="mx-auto max-w-site px-4 sm:px-6 lg:px-8">
        <div class="relative overflow-hidden rounded-[32px] bg-ink p-6 text-white sm:p-12">
          <div class="glow -left-24 -top-24 h-[340px] w-[340px] bg-brand/50" aria-hidden="true"></div>
          <div class="glow -bottom-32 -right-20 h-[340px] w-[340px] bg-sky/40" aria-hidden="true"></div>
          <div class="relative grid gap-10 lg:grid-cols-2 lg:gap-16" data-calculator>
            <div>
              <h2 class="text-4xl font-semibold tracking-[-0.03em] sm:text-5xl">What would a lead <span class="font-serif font-normal italic">cost you?</span></h2>
              <p class="mt-4 text-lg leading-relaxed text-white/75">Move the sliders to match your business.</p>
              <div class="mt-9 space-y-6">
{_slider("budget", "Monthly ad budget", 500, 20000, 250, 3000, "$3,000")}
{_slider("cpc", "Cost per click", 1, 40, 0.5, 6, "$6.00")}
{_slider("rate", "Visitors who get in touch", 1, 20, 0.5, 5, "5%")}
              </div>
            </div>
            <div class="flex flex-col rounded-3xl bg-white p-6 text-ink sm:p-9">
              <p class="text-muted">Estimated cost per lead</p>
              <p class="mt-1 text-6xl font-semibold tracking-[-0.04em] text-brand sm:text-7xl" data-calc-out="cpl">$120</p>
              <dl class="mt-7 grid grid-cols-2 gap-3">
                <div class="rounded-2xl bg-surface p-4"><dt class="text-sm text-muted">Clicks a month</dt><dd class="mt-1 text-2xl font-semibold tracking-tight" data-calc-out="clicks">500</dd></div>
                <div class="rounded-2xl bg-surface p-4"><dt class="text-sm text-muted">Leads a month</dt><dd class="mt-1 text-2xl font-semibold tracking-tight" data-calc-out="leads">25</dd></div>
              </dl>
              <p class="mt-5 rounded-2xl bg-brand-soft p-4 leading-relaxed" data-calc-out="tip">If 7% of visitors got in touch instead, the same budget would bring about 35 leads at $86 each.</p>
              <p class="mt-auto pt-5 text-sm leading-relaxed text-muted">An estimate based on the numbers you choose, not a promise of results. Management fees aren't included.</p>
            </div>
          </div>
        </div>
      </div>
    </section>
'''
