# CHITTI AI — Installation Guide (HMD Vibe2 5G / Android 16)

**Official Product:** CHITTI AI (`com.chitti.assistant`)  
**Founder, Owner & CEO:** RAMMOHAN PANGA  
**Target Profile:** HMD Vibe2 5G (Android 16 / API 36, minSdk 26)

## Option A: Install from GitHub Actions (`app-debug.apk`)
1. Complete the phone-only workflow build in `docs/BUILD_APK_GUIDE.md`.
2. In Chrome on your phone, open the completed green workflow run -> scroll to **Artifacts** -> tap **`chitti-debug-apk`**.
3. Open the Android **Files** app -> **Downloads** -> tap `chitti-debug-apk.zip` -> **Extract**.
4. Tap **`app-debug.apk`** -> **Install**.
5. When Android asks *"For your security, your phone isn't currently allowed to install unknown apps from this source"*, tap **Settings** -> enable **Allow from this source** -> navigate back -> tap **Install**.

## Option B: Post-Install Setup on HMD Vibe2 5G (Android 16)
1. **Verify Identity & Default Privacy:** Launch **CHITTI**. Confirm **Strict Privacy Mode** is `ON` by default (`"My Founder, Owner and CEO is RAMMOHAN PANGA."`).
2. **Test Offline Controls (No API Key Needed):**
   - Tap the Glowing Orb and grant **Microphone (`RECORD_AUDIO`)** when prompted.
   - Say `"What is the time?"`, `"Battery check"`, `"Turn on flashlight"`, or `"Open Camera"`.
3. **Optional Calling, Contacts & Non-Financial SMS:**
   - Grants are requested just-in-time only when you explicitly ask CHITTI to look up a contact, place a confirmed call, send a confirmed SMS, or read non-financial SMS (banking/UPI/OTP SMS are dropped fail-closed).
4. **Optional Accessibility Controls (Android 13–16 Sideload Rule):**
   - On Android 16 sideloaded APKs, **Accessibility** and **Notification Listener** are initially locked under *Restricted Settings*.
   - Open **Android Settings -> Apps -> See all apps -> CHITTI -> three-dot menu (⋮) -> Allow restricted settings**, unlock with Fingerprint/PIN, and only then enable **CHITTI Visible Assistant Control** if desired.
   - Banking/UPI apps remain strictly excluded from Accessibility inspection at all times.
5. **Photos & Documents:**
   - No storage permission is required or requested. Say `"Pick a photo"` or `"Open a PDF document"` to launch Android's official **Photo Picker** or **Storage Access Framework (`OpenDocument`)**.
