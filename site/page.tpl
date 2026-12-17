<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>$title</title>
  <meta name="author" content="$author">
  <link rel="canonical" href="$canonical">
  $head
</head>
<body>
  <main>
    <nav aria-label="Main">
      <a class="mobile-home" href="${prefix}index.html">notebook</a>
      <button class="menu-toggle" type="button" aria-controls="nav-links" aria-expanded="false" aria-label="Open menu" hidden>
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true">
          <path d="M3 6h18M3 12h18M3 18h18"/>
          <path d="M5 5l14 14M19 5L5 19"/>
        </svg>
      </button>
      <div id="nav-links">
        <div>$links</div>
        $github
      </div>
    </nav>
    $body
  </main>
</body>
</html>
