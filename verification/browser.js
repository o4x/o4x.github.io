async function checkNotebook(page, base) {
  const errors = [];
  const onError = error => errors.push(error.message);
  page.on('pageerror', onError);
  const expect = (ok, message) => {
    if (!ok) throw new Error(`${page.url()}: ${message}`);
  };
  const original = page.viewportSize();
  try {
    const sitemap = await (await page.request.get(base + 'sitemap.xml')).text();
    const paths = [...sitemap.matchAll(/<loc>https:\/\/rezadalman\.github\.io\/(.*?)<\/loc>/g)].map(m => m[1]);
    expect(paths.includes('checks.html') && !paths.includes('questions.html'), 'unexpected sitemap');
    for (const path of paths) {
      await page.goto(base + path + '?verify=' + Date.now());
      await page.evaluate(() => document.querySelectorAll('details').forEach(d => d.open = true));
      for (const width of [320, 640, 820, 1200]) {
        await page.setViewportSize({width, height: 800});
        const ok = await page.evaluate(async () => {
          await document.fonts.ready;
          return document.documentElement.scrollWidth <= innerWidth &&
            !document.querySelector('.katex-error, a[href*="questions.html"]') &&
            !!document.querySelector('nav a[data-sym="✓"]');
        });
        expect(ok, `layout, math or navigation failed at ${width}px`);
      }
    }
    await page.setViewportSize({width: 390, height: 844});
    await page.goto(base + 'checks.html?verify=' + Date.now());
    await page.locator('.menu-toggle').click();
    expect(await page.locator('#nav-links a:visible').count() === 6, 'mobile menu');
    await page.keyboard.press('Escape');
    expect(!await page.locator('#nav-links').isVisible(), 'menu did not close');
    expect(await page.locator('#runs article .label').count() >= 6, 'missing check records');
    const links = await page.locator('#replay a[href^="lab.html"]').evaluateAll(as => as.map(a => a.href));
    expect(links.length === 3, 'missing experiment links');
    for (const [i, url] of links.entries()) {
      await page.goto(url);
      if (i < 2) {
        const result = await page.locator('#ratio-result').textContent();
        expect(result.includes(i ? 'Only a yes-instance' : 'fits both cases'), 'threshold');
      } else {
        expect(await page.locator('#agreement').textContent() === 'Both solvers give +6.', 'boundary');
        expect(await page.locator('#sweep-step').inputValue() === '0', 'replay step');
        await page.locator('#sweep-next').click();
        await page.goto(await page.locator('#sweep-link').getAttribute('href'));
        expect(await page.locator('#sweep-step').inputValue() === '1', 'shared step');
        await page.goto(url.replace('260,80,-5', '260,79,-5'));
        expect(await page.locator('#agreement').textContent() === 'Both solvers give +9.', 'outside');
      }
    }
    expect(!errors.length, errors.join('\n'));
    return `Checked ${paths.length} pages, mobile navigation and experiment replays`;
  } finally {
    page.off('pageerror', onError);
    if (original) await page.setViewportSize(original);
  }
}

if (typeof module !== 'undefined') module.exports = checkNotebook;
