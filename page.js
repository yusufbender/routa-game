(() => {
  const store = { get: k => { try { return localStorage.getItem(k); } catch { return null; } }, set: (k, v) => { try { localStorage.setItem(k, v); } catch {} } };
  // Dil: ilk gelişte tarayıcı Türkçe değilse İngilizce sayfa; elle seçilen dil hatırlanır.
  const page = document.documentElement.lang;
  const link = document.querySelector('.lang');
  link.href += location.search;
  link.addEventListener('click', () => store.set('routa-lang', link.dataset.lang));
  if (page === 'tr' && !store.get('routa-lang') && !(navigator.languages || [navigator.language]).some(l => /^tr/i.test(l))) {
    store.set('routa-lang', 'en');
    location.replace('en/' + location.search);
    return;
  }
  // Ziyaretçi kendi utm_* etiketiyle geldiyse Play bağlantısına o geçer.
  const mine = new URLSearchParams(location.search);
  document.querySelectorAll('.cta').forEach(a => {
    const url = new URL(a.href);
    if (mine.has('utm_source')) ['utm_source', 'utm_medium', 'utm_campaign'].forEach(k => mine.get(k) ? url.searchParams.set(k, mine.get(k)) : url.searchParams.delete(k));
    url.searchParams.set('utm_content', a.dataset.pos);
    a.href = url;
  });
  // Videolar ekrana yaklaşınca yüklenir, görünürken oynar.
  const saver = navigator.connection && navigator.connection.saveData;
  let moving = !(matchMedia('(prefers-reduced-motion: reduce)').matches || saver);
  const videos = [...document.querySelectorAll('video')], seen = new Set();
  const load = v => { if (!v.src) v.src = (v.dataset.wide && matchMedia('(min-width:800px)').matches) ? v.dataset.wide : v.dataset.src; };
  const sync = v => { if (moving && seen.has(v)) { load(v); v.play().catch(() => {}); } else v.pause(); };
  const io = new IntersectionObserver(es => es.forEach(e => { e.isIntersecting ? seen.add(e.target) : seen.delete(e.target); sync(e.target); }), { rootMargin: '120px' });
  videos.forEach(v => io.observe(v));
  const motion = document.querySelector('.motion');
  const label = () => { motion.textContent = moving ? motion.dataset.on : motion.dataset.off; };
  motion.addEventListener('click', () => { moving = !moving; label(); videos.forEach(sync); });
  label();
  // Oynanış adımları videoyla birlikte ilerler; dokununca o ana gider.
  const flow = document.querySelector('.flow video'), steps = [...document.querySelectorAll('.flow button')];
  const mark = t => { let on = 0; steps.forEach((b, i) => { if (t >= b.dataset.t - .05) on = i; }); steps.forEach((b, i) => i === on ? b.setAttribute('aria-current', 'step') : b.removeAttribute('aria-current')); };
  flow.addEventListener('timeupdate', () => mark(flow.currentTime));
  steps.forEach(b => b.addEventListener('click', () => {
    load(flow);
    const go = () => { flow.currentTime = +b.dataset.t; flow.play().catch(() => {}); };
    flow.readyState ? go() : flow.addEventListener('loadedmetadata', go, { once: true });
  }));
  mark(0);
  // İlk ekran geçilince indirme çubuğu; sondaki büyük düğme görünürken gizli.
  const bar = document.querySelector('.bar'), hide = new Set();
  const bo = new IntersectionObserver(es => { es.forEach(e => e.isIntersecting ? hide.add(e.target) : hide.delete(e.target)); bar.classList.toggle('on', !hide.size); });
  [document.querySelector('.hero .cta'), document.querySelector('.end .cta')].forEach(x => bo.observe(x));
})();
