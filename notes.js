for (const el of document.querySelectorAll('[data-tex]')) {
  window.katex?.render(el.dataset.tex, el, {
    displayMode: el.matches('[data-display], .equation, .display') || el.parentElement.matches('.display'),
    throwOnError: false
  });
}
