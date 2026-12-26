// Service pages: animated heroes and interactive blocks. Markup lives in tools/service_visuals.py
(() => {
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const num = (v) => Math.round(v).toLocaleString('en-US');
  const fill = (r) => r.style.setProperty('--fill', `${((r.value - r.min) / (r.max - r.min)) * 100}%`);

  // Hero scenes: parts with data-at="n" appear at step n. Plays three times, then rests on the finished picture.
  const wait = (ms) => new Promise((r) => setTimeout(r, ms));
  if (!reduce) $$('[data-scene]').forEach(async (scene) => {
    const last = Number(scene.dataset.scene);
    const pace = Number(scene.dataset.ms) || 1000;
    const parts = $$('[data-at]', scene);
    let visible = !('IntersectionObserver' in window);
    if (!visible) new IntersectionObserver(([e]) => { visible = e.isIntersecting; }, { threshold: 0.15 }).observe(scene);
    scene.classList.add('is-live');
    for (let round = 0; round < 3; round++) {
      for (let step = 1; step <= last; step++) {
        parts.forEach((p) => p.classList.toggle('is-off', Number(p.dataset.at) > step));
        while (!visible || document.hidden) await wait(300);
        await wait(step === last ? 3600 : pace);
      }
    }
  });

  // LinkedIn: profile check
  const profile = $('[data-profile]');
  if (profile) {
    const boxes = $$('[data-check]', profile);
    const update = () => {
      boxes.forEach((b) => $(`[data-part="${b.dataset.check}"]`, profile).classList.toggle('is-off', !b.checked));
      const next = boxes.find((b) => !b.checked);
      $('[data-score]', profile).textContent = boxes.filter((b) => b.checked).length;
      $('[data-next]', profile).textContent = next ? 'Next step:' : 'Great profile.';
      $('[data-tip-out]', profile).textContent = next ? next.dataset.tip : 'Now it needs the right people to see it, and that\'s where content and outreach come in.';
    };
    profile.addEventListener('change', update);
    update();
  }

  // Account-based marketing: one company, different messages
  const messages = $('[data-messages]');
  if (messages) {
    const all = JSON.parse(messages.dataset.messages);
    const labels = { linkedin: 'LinkedIn message', email: 'Email', mail: 'Handwritten note' };
    const pick = { role: 'it', channel: 'linkedin' };
    messages.addEventListener('click', (e) => {
      const b = e.target.closest('button');
      if (!b) return;
      const group = b.dataset.role ? 'role' : 'channel';
      pick[group] = b.dataset[group];
      $$(`button[data-${group}]`, messages).forEach((x) => x.setAttribute('aria-pressed', String(x === b)));
      $('[data-msg-card]', messages).dataset.msgCard = pick.channel;
      $('[data-msg-label]', messages).textContent = labels[pick.channel];
      const text = $('[data-msg-text]', messages);
      text.textContent = all[pick.role][pick.channel];
      if (!reduce && text.animate) text.animate([{ opacity: 0, transform: 'translateY(8px)' }, { opacity: 1, transform: 'none' }], { duration: 350, easing: 'ease-out' });
    });
  }

  // Outbound: meetings calculator
  const outbound = $('[data-outbound]');
  if (outbound) {
    const out = (k, v) => { $(`[data-out="${k}"]`, outbound).textContent = v; };
    const update = () => {
      const [people, reply, meet, deal] = ['people', 'reply', 'meet', 'deal'].map((k) => Number($(`[data-in="${k}"]`, outbound).value));
      const replies = Math.round((people * reply) / 100);
      const meetings = Math.round((replies * meet) / 100);
      const shown = meetings < 1 ? 'Under 1' : num(meetings);
      out('people', num(people)); out('reply', `${reply}%`); out('meet', `${meet}%`); out('deal', `$${num(deal)}`);
      out('meetings', shown); out('f-people', num(people)); out('replies', num(replies)); out('f-meetings', shown);
      out('value', meetings < 1 ? 'With these numbers, you may not get a meeting every month. Reaching more of the right people would help.'
        : `If every meeting became a real opportunity, that would be about $${num(meetings * deal)} in potential pipeline a month.`);
      $('[data-funnel="replies"]', outbound).style.setProperty('--w', `${62 + reply * 2}%`);
      $('[data-funnel="meetings"]', outbound).style.setProperty('--w', `${46 + meet * 0.25 + reply * 1.2}%`);
      $$('input', outbound).forEach(fill);
    };
    outbound.addEventListener('input', update);
    update();
  }

  // Social media: week planner
  const cal = $('[data-calendar]');
  if (cal) {
    const formats = { li: ['Post', 'Carousel', 'Lead magnet'], ig: ['Reel', 'Story', 'Carousel'], fb: ['Photo', 'Video', 'Offer'] };
    const days = { 2: [1, 3], 3: [0, 2, 4], 4: [0, 1, 3, 4], 5: [0, 1, 2, 3, 4], 6: [0, 1, 2, 3, 4, 5], 7: [0, 1, 2, 3, 4, 5, 6] };
    const range = $('[data-in="posts"]', cal);
    const buttons = $$('[data-platform]', cal);
    const update = () => {
      const on = buttons.filter((b) => b.getAttribute('aria-pressed') === 'true');
      const n = Number(range.value);
      $$('[data-day]', cal).forEach((slot) => {
        slot.textContent = '';
        const i = days[n].indexOf(Number(slot.dataset.day));
        if (i < 0) return;
        const b = on[i % on.length];
        const k = b.dataset.platform;
        const tile = document.createElement('span');
        tile.className = `cal-tile cal-${k}`;
        tile.style.animationDelay = `${i * 50}ms`;
        const icon = $('svg', b).cloneNode(true);
        const label = document.createElement('span');
        label.className = 'cal-label';
        label.textContent = formats[k][Math.floor(i / on.length) % 3];
        tile.append(icon, label);
        slot.append(tile);
      });
      const used = Math.min(on.length, n);
      $('[data-out="posts"]', cal).textContent = n;
      $('[data-out="cal"]', cal).textContent = `About ${Math.round((n * 52) / 12)} posts a month ${used === 1 ? `on ${on[0].textContent.trim()}` : `across ${used} platforms`}.`;
      fill(range);
    };
    range.addEventListener('input', update);
    buttons.forEach((b) => b.addEventListener('click', () => {
      const pressed = b.getAttribute('aria-pressed') === 'true';
      if (pressed && buttons.filter((x) => x.getAttribute('aria-pressed') === 'true').length === 1) return; // keep at least one
      b.setAttribute('aria-pressed', String(!pressed));
      update();
    }));
    update();
  }

  // Websites: before and after
  const compare = $('[data-compare]');
  if (compare) {
    const input = $('[data-compare-in]', compare);
    const update = () => compare.style.setProperty('--pos', `${input.value}%`);
    input.addEventListener('input', update);
    update();
  }
})();
