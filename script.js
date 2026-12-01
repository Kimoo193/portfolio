// Kareem Mohamed — portfolio
const root = document.documentElement;
root.classList.add('js');
requestAnimationFrame(() => root.classList.add('ready'));

// Theme: follows the OS until the visitor picks one.
const themeBtn = document.getElementById('theme');
const isDark = () =>
  root.dataset.theme ? root.dataset.theme === 'dark'
    : matchMedia('(prefers-color-scheme: dark)').matches;
const labelTheme = () =>
  themeBtn.setAttribute('aria-label', isDark() ? 'Switch to light theme' : 'Switch to dark theme');
labelTheme();
themeBtn.addEventListener('click', () => {
  const next = isDark() ? 'light' : 'dark';
  root.dataset.theme = next;
  localStorage.setItem('theme', next);
  labelTheme();
});

// Top bar border once the page scrolls.
const bar = document.querySelector('.bar');
const onScroll = () => bar.classList.toggle('scrolled', scrollY > 8);
addEventListener('scroll', onScroll, { passive: true });
requestAnimationFrame(onScroll);

// Scroll reveal.
const reveals = document.querySelectorAll('.reveal');
if ('IntersectionObserver' in window) {
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => {
      if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
    });
  }, { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });
  reveals.forEach((el) => io.observe(el));
} else {
  reveals.forEach((el) => el.classList.add('in'));
}

// Highlight the nav link of the section in view.
const links = [...document.querySelectorAll('.nav a[href^="#"]')];
const sections = links.map((a) => document.querySelector(a.getAttribute('href')));
const navIo = new IntersectionObserver((entries) => {
  entries.forEach((e) => {
    if (!e.isIntersecting) return;
    links.forEach((a) => a.classList.toggle('on', a.getAttribute('href') === '#' + e.target.id));
  });
}, { rootMargin: '-45% 0px -50% 0px' });
sections.forEach((s) => s && navIo.observe(s));

// Screenshot viewer.
const viewer = document.getElementById('viewer');
if (viewer) {
const vBody = document.getElementById('viewer-body');
const vCap = document.getElementById('viewer-cap');
document.querySelectorAll('.shot').forEach((btn) => {
  btn.addEventListener('click', () => {
    const img = btn.querySelector('img');
    const full = new Image();
    full.src = btn.dataset.full;
    full.alt = img.alt;
    vBody.replaceChildren(full);
    vCap.textContent = btn.dataset.caption || '';
    viewer.classList.toggle('narrow', img.naturalHeight > img.naturalWidth);
    viewer.showModal();
  });
});
viewer.addEventListener('click', (e) => { if (e.target === viewer) viewer.close(); });
}

// Hero depth: screens drift slightly with the pointer (mouse devices, motion allowed).
const screens = document.querySelector('.screens');
if (screens && matchMedia('(pointer: fine) and (prefers-reduced-motion: no-preference)').matches) {
  let raf = 0;
  addEventListener('pointermove', (e) => {
    if (raf) return;
    raf = requestAnimationFrame(() => {
      raf = 0;
      screens.style.setProperty('--px', ((e.clientX / innerWidth) - 0.5).toFixed(3));
      screens.style.setProperty('--py', ((e.clientY / innerHeight) - 0.5).toFixed(3));
    });
  }, { passive: true });
}

// Hero scroll depth: portrait, screen and phone move at different speeds while the hero scrolls away.
if (screens && matchMedia('(prefers-reduced-motion: no-preference)').matches) {
  let sraf = 0;
  const onHeroScroll = () => {
    if (sraf) return;
    sraf = requestAnimationFrame(() => {
      sraf = 0;
      screens.style.setProperty('--sy', Math.min(scrollY / innerHeight, 1).toFixed(3));
    });
  };
  addEventListener('scroll', onHeroScroll, { passive: true });
}
