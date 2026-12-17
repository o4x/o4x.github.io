function revealTopic() {
  const row = document.getElementById(location.hash.slice(1));
  if (row?.matches('details.row')) row.open = true;
}

revealTopic();
window.addEventListener('hashchange', revealTopic);

for (const el of document.querySelectorAll('[data-tex]')) {
  window.katex?.render(el.dataset.tex, el, {
    displayMode: el.matches('[data-display], .equation, .display') || el.parentElement.matches('.display'),
    throwOnError: false
  });
}
