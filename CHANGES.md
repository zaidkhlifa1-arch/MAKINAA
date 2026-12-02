# MAKINAA update v4 — changes
Files changed: game.html, index.html, play-manifest.webmanifest (play-sw.js, package.json, README-AR.md unchanged).

1. How to Play furniture bug — NOT changed. The supplied files contain no lobby furniture artwork and no absolutely-positioned Rules/Roles icons (lobby = CSS gradient, How to Play = two flex cards). Need the file/screenshot of the build that has the furniture.
2. Intro "Developed by zayd": 5.0 s (CSS 5 s + removed at 5000 ms), per-letter golden reveal, glow, embers, light sweep, fade-out. Plays once per app start.
3. Tounsi m7ar7er +18: exact phrases with seat numbers (not names) for accuse button, log, caption, announcer, caught-lying. "موت عصبة!" is now big slam + screen shake, ONLY in +18, once per real card loss/elimination (incl. 13-money). Website language section lists all 4 languages.
4. iPhone: manifest standalone, Apple meta + touch icon, iOS-only install steps (game banner + website), hidden when already installed; Android APK card untouched (hidden only for iPhone/iPad).

5. How to Play ghosting fix (found from your screenshots): the overlay faded in with an opacity animation, so the lobby (title, buttons, profile card, ? button) showed through it. Overlay is now solid from the first frame and the lobby/maniac/floating buttons are hidden underneath while it is open (body.h-open).

6. Android app voice: inside the Capacitor app the announcer now uses the native TextToSpeech plugin (WebView speechSynthesis is unreliable there), with the existing online voice as fallback; offline = skipped silently, auto-recovers on reconnect/app resume. Browser voice path unchanged. See ANDROID-TTS-SETUP.md (one build.yml step needed).
7. +18 phrases now use real player names (not numbers) in logs, captions and announcer; names wrapped in bidi isolates in written text; profile renames apply immediately.

8. Smoothness: lighter "موت عصبة!" slam (no animated blur/gradients; opacity+transform only), intro without per-letter blur, timer overlay updates DOM only when the second changes, low-effects mode engages at <45fps (was <37) and covers flying cards/maniac glow, layer hints for maniac and flying cards.
