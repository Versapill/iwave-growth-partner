// Homepage: goal picker and the process line that lights up on scroll (scenes run from service-pages.js)
(() => {
  // Goal picker: show the services that fit the chosen goal
  const goals = document.querySelector('[data-goals]');
  if (goals) {
    const buttons = [...goals.querySelectorAll('[data-goal]')];
    const show = (key) => {
      buttons.forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.goal === key)));
      goals.querySelectorAll('[data-goal-panel]').forEach((p) => { p.classList.toggle('hidden', p.dataset.goalPanel !== key); p.classList.toggle('grid', p.dataset.goalPanel === key); });
    };
    buttons.forEach((b) => b.addEventListener('click', () => show(b.dataset.goal)));
    show(buttons[0].dataset.goal);
  }

  // Process: each step's line fills as it moves up the screen; steps in one row fill one after another
  const steps = [...document.querySelectorAll('[data-step-line]')];
  if (steps.length && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    let queued = false;
    const draw = () => {
      queued = false;
      const vh = window.innerHeight;
      const tops = steps.map((s) => s.getBoundingClientRect().top);
      steps.forEach((s, i) => {
        const row = tops.filter((t) => Math.abs(t - tops[i]) < 4).length;
        const place = tops.slice(0, i).filter((t) => Math.abs(t - tops[i]) < 4).length;
        const seen = (vh * 0.88 - tops[i]) / (vh * (row > 1 ? 0.5 : 0.25));
        const fill = Math.max(0, Math.min(1, seen * row - place));
        s.style.setProperty('--fill', fill.toFixed(3));
        s.classList.toggle('is-lit', fill > 0.05);
      });
    };
    const queue = () => { if (!queued) { queued = true; requestAnimationFrame(draw); } };
    window.addEventListener('scroll', queue, { passive: true });
    window.addEventListener('resize', queue);
    steps[0].parentElement.classList.add('is-live');
    draw();
  }
})();
