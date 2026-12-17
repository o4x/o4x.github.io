(() => {
  const system = matchMedia('(prefers-color-scheme: dark)');
  let choice;
  try { choice = localStorage.getItem('theme'); } catch {}

  const picker = document.createElement('div');
  picker.className = 'theme-picker';
  picker.setAttribute('role', 'group');
  picker.setAttribute('aria-label', 'Color theme');
  picker.innerHTML = `
    <button type="button" value="device">Device</button>
    <button type="button" value="light">Light</button>
    <button type="button" value="dark">Dark</button>`;

  function apply() {
    const mode = choice === 'light' || choice === 'dark' ? choice : 'device';
    document.documentElement.dataset.theme = mode === 'device' ? (system.matches ? 'dark' : 'light') : mode;
    for (const button of picker.children) {
      button.setAttribute('aria-pressed', String(button.value === mode));
    }
  }

  apply();
  document.addEventListener('DOMContentLoaded', () => document.querySelector('main').append(picker));
  picker.addEventListener('click', event => {
    if (!event.target.matches('button')) return;
    choice = event.target.value;
    apply();
    try { localStorage.setItem('theme', choice); } catch {}
  });
  system.addEventListener('change', apply);
  window.addEventListener('storage', event => {
    if (event.key === 'theme' || event.key === null) {
      choice = event.newValue;
      apply();
    }
  });
})();
