# Android announcer voice: one build step you must add (I could not see build.yml)

The game now speaks through the native Capacitor TextToSpeech plugin inside the app (already in package.json),
and falls back to the online voice if the phone has no engine/language. On Android 11+ the app must be allowed
to see the phone's TTS engine, otherwise the plugin cannot bind to it. Add this step to .github/workflows/build.yml
AFTER the Android project is created/synced (after `npx cap add android` / `npx cap sync`) and BEFORE gradle:

      - name: Allow text-to-speech engine (Android 11+)
        run: |
          f=android/app/src/main/AndroidManifest.xml
          grep -q TTS_SERVICE "$f" || sed -i 's#</manifest>#    <queries><intent><action android:name="android.intent.action.TTS_SERVICE"/></intent></queries>\n</manifest>#' "$f"

Phone requirement: Settings > System > Languages > Text-to-speech output should have "Speech Recognition & Synthesis by Google"
(English; Arabic voice data optional - without it Arabic lines use the online voice).
If you can, send me build.yml and I will insert the step myself.
