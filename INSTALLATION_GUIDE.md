# CHITTI AI — Installation Guide (Android 8.0–16 Phones & Tablets)

**Official Product:** CHITTI AI (`com.chitti.assistant`)  
**Founder, Owner & CEO:** RAMMOHAN PANGA  
**Supported Devices:** Android phones, foldables, and tablets (`minSdk 26` / Android 8.0 through `targetSdk 36` / Android 16 across Pixel, Samsung, Xiaomi, OnePlus/Oppo, Vivo, Motorola, Nothing, HMD Vibe2 5G)

## Option A: Install from GitHub Actions (`app-debug.apk`)
1. Complete the workflow build in `docs/BUILD_APK_GUIDE.md` (or run `./gradlew assembleDebug` in Android Studio).
2. Download and extract the **`chitti-debug-apk`** artifact from GitHub Actions (`app-debug.apk`).
3. Tap **`app-debug.apk`** -> **Install**.
4. When Android prompts *"For your security, your phone isn't currently allowed to install unknown apps from this source"*, tap **Settings** -> enable **Allow from this source** -> go back -> tap **Install**.

## Option B: Post-Install Setup on Supported Android Phones & Tablets
1. **Verify Identity & Default Privacy:** Launch **CHITTI**. Confirm **Strict Privacy Mode** is `ON` by default (`"My Founder, Owner and CEO is RAMMOHAN PANGA."`).
2. **Test Offline Controls (No API Key Needed):**
   - Tap the Glowing Orb and grant **Microphone (`RECORD_AUDIO`)** when prompted.
   - Say `"What is the time?"`, `"Battery check"`, `"Turn on flashlight"` (if hardware flash exists), or `"Open Camera"`.
3. **Optional Calling, Contacts & Non-Financial SMS:**
   - Grants are requested just-in-time only when you explicitly ask CHITTI to look up a contact, place a confirmed call, send a confirmed SMS, or read non-financial SMS (banking/UPI/OTP SMS are dropped fail-closed). On Wi-Fi-only tablets without `FEATURE_TELEPHONY`, CHITTI reports clearly that cellular call/SMS hardware is unavailable.
4. **Banking & UPI Rule:**
   - You may ask CHITTI to **open** a banking or UPI app explicitly (e.g., `"Open Google Pay"`). Once opened, CHITTI's Accessibility, notification reader, and capture guards **fail closed**—zero reading, scrolling, typing, or automation inside financial apps.
5. **Optional Accessibility Controls (Android 13–16 Sideload Rule):**
   - On Android 13–16 sideloaded APKs, **Accessibility** and **Notification Listener** are initially locked under *Restricted Settings*.
   - Open **Android Settings -> Apps -> See all apps -> CHITTI -> three-dot menu (⋮) -> Allow restricted settings**, unlock with Fingerprint/PIN, and only then enable **CHITTI Visible Assistant Control** if desired.
6. **Photos & Documents:**
   - No broad storage permission is requested. Say `"Pick a photo"` or `"Open a PDF document"` to launch Android's official **Photo Picker** or **Storage Access Framework (`OpenDocument`)**.
7. **OEM Battery Settings (Samsung / Xiaomi / Oppo / Vivo):**
   - Tap-to-talk in foreground works without any battery changes. Only if using optional Wake-Word or 15-min background health checks, exempt CHITTI from aggressive OEM battery killing (see `docs/ANDROID_COMPATIBILITY_MATRIX.md`).
