function experimentLink(element, params, anchor) {
  const url = new URL(location.pathname, location.origin);
  url.search = new URLSearchParams(params);
  url.hash = anchor;
  element.href = url.href;
  if (element.nextElementSibling?.classList.contains('copy-link')) return;
  if (!navigator.clipboard) return;
  const copy = document.createElement('button');
  copy.type = 'button';
  copy.className = 'copy-link';
  copy.textContent = 'Copy link';
  let timer;
  copy.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(element.href);
      copy.textContent = 'Copied';
    } catch {
      copy.textContent = 'Copy the link above';
    }
    clearTimeout(timer);
    timer = setTimeout(() => { copy.textContent = 'Copy link'; }, 2000);
  });
  element.after(copy);
}
