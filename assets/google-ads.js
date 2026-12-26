// Google Ads service page: hero search demo and cost-per-lead calculator
(() => {
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const wait = (ms) => new Promise((r) => setTimeout(r, ms));

  // Search demo: type a search, show the ad, click it, show the lead. Two rounds, then it rests.
  const demo = document.querySelector('[data-ads-demo]');
  if (demo && !reduce) {
    const el = (k) => demo.querySelector(`[data-ads-${k}]`);
    const examples = [
      ['erp consultant for manufacturers', 'ERP Consultants for Manufacturers', 'Talk to a specialist. Book a free consultation.', 'Consultation booked'],
      ['office cleaning company near me', 'Office Cleaning in Your Area', 'Clear prices. Get a quote today.', 'Quote requested'],
      ['payroll software for agencies', 'Payroll Software for Agencies', 'See how it works in a short demo.', 'Demo booked'],
    ];
    let visible = true;
    if ('IntersectionObserver' in window) new IntersectionObserver(([e]) => { visible = e.isIntersecting; }).observe(demo);
    const ready = async () => { while (!visible || document.hidden) await wait(300); };
    (async () => {
      for (let i = 0; i < examples.length * 2 + 1; i++) {
        const [query, title, text, lead] = examples[i % examples.length];
        await ready();
        demo.dataset.step = 'typing';
        await wait(450);
        el('title').textContent = title; el('text').textContent = text; el('lead').textContent = lead;
        for (let n = 1; n <= query.length; n++) { el('query').textContent = query.slice(0, n); await wait(42); }
        await wait(350);
        demo.dataset.step = 'result';
        await wait(1100);
        demo.dataset.step = 'click';
        await wait(900);
        demo.dataset.step = 'lead';
        await wait(2600);
      }
    })();
  }

  // Calculator
  const calc = document.querySelector('[data-calculator]');
  if (calc) {
    const out = (k, v) => { calc.querySelector(`[data-calc-out="${k}"]`).textContent = v; };
    const money = (v, d = 0) => '$' + v.toLocaleString('en-US', { minimumFractionDigits: d, maximumFractionDigits: d });
    const count = (v) => Math.round(v).toLocaleString('en-US');
    const update = () => {
      const [budget, cpc, rate] = ['budget', 'cpc', 'rate'].map((k) => Number(calc.querySelector(`[data-calc="${k}"]`).value));
      const cpl = (r) => cpc / (r / 100);
      const better = rate + 2;
      out('budget', money(budget)); out('cpc', money(cpc, 2)); out('rate', rate + '%');
      out('cpl', money(cpl(rate))); out('clicks', count(budget / cpc)); out('leads', budget < cpl(rate) ? 'Under 1' : count(budget / cpl(rate)));
      const n = Math.round(budget / cpl(better));
      out('tip', n < 1 ? 'At this budget there may not be enough clicks to bring in a lead every month.'
        : `If ${better}% of visitors got in touch instead, the same budget would bring about ${count(n)} ${n === 1 ? 'lead' : 'leads'} at ${money(cpl(better))} each.`);
      calc.querySelectorAll('[data-calc]').forEach((i) => i.style.setProperty('--fill', `${((i.value - i.min) / (i.max - i.min)) * 100}%`));
    };
    calc.addEventListener('input', update);
    update();
  }
})();
