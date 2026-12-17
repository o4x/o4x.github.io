(() => {
  const system = matchMedia('(prefers-color-scheme: dark)');
  let choice;
  try { choice = localStorage.getItem('theme'); } catch {}

  const picker = document.createElement('div');
  picker.className = 'theme-picker';
  picker.setAttribute('role', 'group');
  picker.setAttribute('aria-label', 'Color theme');
  picker.innerHTML = `
    <button type="button" value="device">device</button>
    <button type="button" value="light">light</button>
    <button type="button" value="dark">dark</button>`;

  const toggle = document.createElement('button');
  toggle.type = 'button';
  toggle.className = 'theme-toggle';
  toggle.innerHTML = `<svg viewBox="0 0 16 16" aria-hidden="true">
    <circle cx="8" cy="8" r="6.5" fill="none" stroke="currentColor" stroke-width="1.5"/>
    <path d="M8 1.5a6.5 6.5 0 0 1 0 13z" fill="currentColor"/></svg>`;

  const metas = document.querySelectorAll('meta[name="theme-color"]');
  for (const meta of metas) meta.dataset.media = meta.media;

  function apply() {
    const mode = choice === 'light' || choice === 'dark' ? choice : 'device';
    const theme = mode === 'device' ? (system.matches ? 'dark' : 'light') : mode;
    document.documentElement.dataset.theme = theme;
    for (const meta of metas) {
      meta.media = mode === 'device' ? meta.dataset.media
        : meta.dataset.media.includes(theme) ? 'all' : 'not all';
    }
    for (const button of picker.children) {
      button.setAttribute('aria-pressed', String(button.value === mode));
    }
    const other = theme === 'dark' ? 'light' : 'dark';
    toggle.value = other;
    toggle.setAttribute('aria-label', `Switch to ${other} theme`);
    toggle.title = `Switch to ${other} theme`;
  }

  function choose(value) {
    choice = value;
    apply();
    try { localStorage.setItem('theme', choice); } catch {}
  }

  apply();
  document.addEventListener('DOMContentLoaded', () => {
    document.querySelector('main').append(picker);
    document.querySelector('nav')?.append(toggle);
  });
  picker.addEventListener('click', event => {
    if (event.target.matches('button')) choose(event.target.value);
  });
  toggle.addEventListener('click', () => choose(toggle.value));
  system.addEventListener('change', apply);
  window.addEventListener('storage', event => {
    if (event.key === 'theme' || event.key === null) {
      choice = event.newValue;
      apply();
    }
  });
})();
