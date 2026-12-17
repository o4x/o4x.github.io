(() => {
  const system = matchMedia('(prefers-color-scheme: dark)');
  let choice;
  try { choice = localStorage.getItem('theme'); } catch {}

  const picker = document.createElement('label');
  picker.className = 'theme-picker';
  picker.innerHTML = `<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
    <path class="device" d="M3 4H21V17H3Z M12 17V21 M8 21H16"/>
    <path class="moon" d="M20.7 14A9 9 0 0 1 10 3.3 9 9 0 1 0 20.7 14Z"/>
    <g class="sun"><circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.4 1.4m11.2 11.2L19 19M5 19l1.4-1.4M17.6 6.4 19 5"/></g>
  </svg>
  <select aria-label="Color theme">
    <option value="device">Device</option>
    <option value="light">Light</option>
    <option value="dark">Dark</option>
  </select>`;
  const select = picker.querySelector('select');

  function apply() {
    const mode = choice === 'light' || choice === 'dark' ? choice : 'device';
    document.documentElement.dataset.theme = mode === 'device' ? (system.matches ? 'dark' : 'light') : mode;
    picker.dataset.mode = select.value = mode;
  }

  apply();
  document.addEventListener('DOMContentLoaded', () => document.querySelector('nav').append(picker));
  select.addEventListener('change', () => {
    choice = select.value;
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
