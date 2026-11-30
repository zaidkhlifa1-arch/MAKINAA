# Creates play/index.html from game.html (game.html itself is never modified): adds PWA tags + service worker.
import sys
src, dst = sys.argv[1], sys.argv[2]
h = open(src, encoding='utf-8').read()
head = ('<link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="../apple-touch-icon.png">'
        '<meta name="theme-color" content="#0b0612"><meta name="mobile-web-app-capable" content="yes">'
        '<meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">'
        '<meta name="apple-mobile-web-app-title" content="MAKINAA">')
sw = '<script>if("serviceWorker"in navigator)addEventListener("load",function(){navigator.serviceWorker.register("sw.js")})</script>'
assert '</head>' in h and '</body>' in h
h = h.replace('</head>', head + '</head>', 1)
i = h.rfind('</body>')
h = h[:i] + sw + h[i:]
open(dst, 'w', encoding='utf-8').write(h)
