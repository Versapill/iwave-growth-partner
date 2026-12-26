// Shared behaviour for every page: footer year, header background on scroll, mobile menu
// Year
document.querySelector('[data-year]').textContent = new Date().getFullYear();

// Header background once scrolled
const header = document.querySelector('[data-header]');
const onScroll = () => {
  const scrolled = window.scrollY > 12;
  header.classList.toggle('bg-white/85', scrolled);
  header.classList.toggle('backdrop-blur-md', scrolled);
  header.classList.toggle('shadow-[0_1px_0_#E6E6EF]', scrolled);
};
window.addEventListener('scroll', onScroll, { passive: true });
onScroll();

// Mobile menu
const menuBtn = document.querySelector('[data-menu-btn]');
const menu = document.querySelector('[data-menu]');
const setMenu = (open) => {
  menu.classList.toggle('hidden', !open);
  menuBtn.setAttribute('aria-expanded', String(open));
  menuBtn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
};
menuBtn.addEventListener('click', () => setMenu(menuBtn.getAttribute('aria-expanded') !== 'true'));
menu.querySelectorAll('a').forEach((a) => a.addEventListener('click', () => setMenu(false)));
document.addEventListener('keydown', (e) => { if (e.key === 'Escape') setMenu(false); });

// Services dropdown (desktop): Escape or choosing a link closes it until the pointer or focus leaves
const svcNav = document.querySelector('[data-svc-nav]');
if (svcNav) {
  const close = () => svcNav.classList.add('is-closed');
  const reset = () => svcNav.classList.remove('is-closed');
  document.addEventListener('keydown', (e) => {
    if (e.key !== 'Escape' || !svcNav.matches(':hover, :focus-within')) return;
    if (svcNav.contains(document.activeElement)) svcNav.querySelector('a').focus();
    close();
  });
  svcNav.addEventListener('click', (e) => { if (e.target.closest('a')) close(); });
  svcNav.addEventListener('mouseleave', reset);
  svcNav.addEventListener('focusout', (e) => { if (!svcNav.contains(e.relatedTarget)) reset(); });
}

// Services list in the mobile menu
const svcToggle = document.querySelector('[data-svc-toggle]');
if (svcToggle) svcToggle.addEventListener('click', () => {
  const open = svcToggle.getAttribute('aria-expanded') !== 'true';
  svcToggle.setAttribute('aria-expanded', String(open));
  svcToggle.setAttribute('aria-label', open ? 'Hide services' : 'Show all services');
  document.getElementById('mobile-services').classList.toggle('hidden', !open);
});

// Case study charts: bars and dots fill in when they scroll into view
(() => {
  if (!('IntersectionObserver' in window) || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const seen = new IntersectionObserver((entries) => entries.forEach((e) => {
    if (!e.isIntersecting) return;
    e.target.classList.remove('is-waiting');
    seen.unobserve(e.target);
  }), { threshold: 0.2 });
  document.querySelectorAll('[data-bars]').forEach((el) => { el.classList.add('is-waiting'); seen.observe(el); });
})();
