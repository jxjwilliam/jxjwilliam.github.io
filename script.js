(() => {
  const toggle = document.querySelector('.language-toggle');
  const form = document.querySelector('#contact-form');
  const setLanguage = (lang) => {
    document.body.dataset.lang = lang;
    document.documentElement.lang = lang;
    document.title = lang === 'en' ? 'William Jiang — AI Consultant & Full-Stack Engineer' : 'William Jiang 姜小军 — AI 技术顾问与全栈工程师';
    document.querySelectorAll('#service option').forEach((option) => {
      option.textContent = option.getAttribute(lang === 'en' ? 'data-en-label' : 'data-zh-label');
    });
    toggle.setAttribute('aria-label', lang === 'en' ? 'Switch to Chinese' : '切换到英文');
    toggle.innerHTML = lang === 'en' ? '中文 <span>↗</span>' : 'EN <span>↗</span>';
    try { localStorage.setItem('wj-language', lang); } catch (_) {}
  };
  let saved = 'en';
  try { saved = localStorage.getItem('wj-language') || 'en'; } catch (_) {}
  setLanguage(saved);
  toggle.addEventListener('click', () => setLanguage(document.body.dataset.lang === 'en' ? 'zh' : 'en'));

  form.addEventListener('submit', (event) => {
    event.preventDefault();
    const data = new FormData(form);
    const subject = encodeURIComponent(`Project inquiry: ${data.get('service')}`);
    const body = encodeURIComponent(`Name: ${data.get('name')}\nEmail: ${data.get('email')}\nService: ${data.get('service')}\n\n${data.get('message')}`);
    window.location.href = `mailto:jxjwilliam@gmail.com?subject=${subject}&body=${body}`;
  });
})();

(() => {
  const slides = [...document.querySelectorAll('.gallery-slide')];
  const dots = [...document.querySelectorAll('.gallery-progress i')];
  const play = document.querySelector('[data-play]');
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
  let index = 0;
  let playing = !reduced.matches;
  let timer;
  const show = (next) => {
    index = (next + slides.length) % slides.length;
    slides.forEach((slide, i) => {
      slide.hidden = i !== index;
      slide.classList.toggle('active', i === index);
      dots[i].classList.toggle('active', i === index);
    });
  };
  const schedule = () => {
    clearInterval(timer);
    play.textContent = playing ? 'Ⅱ' : '▶';
    play.setAttribute('aria-label', playing ? 'Pause slideshow' : 'Play slideshow');
    if (playing && !document.hidden) timer = setInterval(() => show(index + 1), 6500);
  };
  document.querySelector('[data-prev]').addEventListener('click', () => {show(index - 1); schedule();});
  document.querySelector('[data-next]').addEventListener('click', () => {show(index + 1); schedule();});
  play.addEventListener('click', () => {playing = !playing; schedule();});
  document.addEventListener('visibilitychange', schedule);
  reduced.addEventListener('change', () => {playing = !reduced.matches; schedule();});
  schedule();
})();
