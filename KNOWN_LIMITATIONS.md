# CHITTI AI — Known Limitations & Android 16 / OEM Notes

*(Companion summary to `docs/KNOWN_LIMITATIONS_AND_OEM_GUIDE.md`.)*

## 1. Android OS Security Boundaries (By Design)
- **Wi-Fi / Bluetooth / Mobile Data / Location Direct Toggles:** Restricted on Android 10–16 for non-system apps; CHITTI opens official Settings panels instead.
- **Silent Calling, Silent SMS & Silent Emergency Dial:** Blocked by design; all calls (`CALL_PHONE` / Dialer), SMS (`SEND_SMS` / Draft), and Emergency `112` require preview and explicit user tap.
- **Background Gallery / File Scanning:** Intentionally impossible (`READ_MEDIA_*` / `READ_EXTERNAL_STORAGE` omitted); CHITTI accesses only the single file or visual item picked by the user via Android Pickers.
- **WorkManager Periodic Minimum:** Android enforces a `15`-minute minimum interval (`HealthScheduler.kt`).

## 2. Sideloaded APK Notes on HMD Vibe2 5G (Android 16)
- **Restricted Settings Gate:** Sideloaded `app-debug.apk` packages require tapping **Settings -> Apps -> CHITTI -> ⋮ -> Allow restricted settings** before Android allows enabling Accessibility or Notification Listener.
- **Voice Recognition != Strong Authentication:** Speech alone can be spoofed; `ProfileManager` blocks voice-only elevation to `Owner` and requires hardware `BiometricPrompt` or screen lock / per-profile PIN verification.
- **Standalone APK External AI Endpoint:** Unless you deploy your own `server.ts` instance with `GEMINI_API_KEY` and update `CHITTI_AI_ENDPOINT`, standalone APKs built from exported code may hit sandbox/quota unavailability for External AI while offline local controls keep working normally.

## 3. Build Environment Limitation
- This AI Studio workspace lacks JDK 17 and the Android SDK (`platforms;android-36`). Compile `app-debug.apk` using `.github/workflows/android.yml` (Phone-Only) or Android Studio.
