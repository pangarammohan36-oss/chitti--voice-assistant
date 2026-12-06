# CHITTI AI — Known Limitations & Multi-Device / OEM Notes

*(Companion summary to `docs/ANDROID_COMPATIBILITY_MATRIX.md` & `docs/KNOWN_LIMITATIONS_AND_OEM_GUIDE.md`.)*

## 1. Android OS Security Boundaries (By Design)
- **Wi-Fi / Bluetooth / Mobile Data / Location Direct Toggles:** Restricted on Android 10–16 for non-system apps; CHITTI opens official Settings panels instead.
- **Silent Calling, Silent SMS & Silent Emergency Dial:** Blocked by design; all calls (`CALL_PHONE` / Dialer), SMS (`SEND_SMS` / Draft), and Emergency `112` require preview and explicit user tap.
- **Banking/UPI Post-Open Zero-Access:** CHITTI can open a banking/UPI app only when explicitly asked by the user; once active, CHITTI cannot inspect UI nodes, notifications, OTP/bank SMS, or automate actions inside it.
- **Background Gallery / File Scanning:** Intentionally impossible (`READ_MEDIA_*` / `READ_EXTERNAL_STORAGE` omitted); CHITTI accesses only the single file or visual item picked by the user via Android Pickers.
- **WorkManager Periodic Minimum:** Android enforces a `15`-minute minimum interval (`HealthScheduler.kt`).

## 2. Multi-Device & Hardware Fallbacks (`minSdk 26` – `targetSdk 36`)
- **Restricted Settings Gate (Android 13–16 Sideloads):** Sideloaded `app-debug.apk` packages require **Settings -> Apps -> CHITTI -> ⋮ -> Allow restricted settings** before Android permits enabling Accessibility or Notification Listener.
- **API-Level Features:** `PowerManager.currentThermalStatus` requires API 29+ (`Android 10+`), and `createOnDeviceSpeechRecognizer` requires API 31+ (`Android 12+`). Older supported devices (`API 26–30`) degrade gracefully without crashing.
- **Wi-Fi-Only Tablets / Flashless Devices:** Devices without `FEATURE_TELEPHONY` or `FEATURE_CAMERA_FLASH` show explicit informative fallbacks instead of failing unexpectedly.
- **Voice Recognition != Strong Authentication:** Speech alone can be spoofed; `ProfileManager` blocks voice-only elevation to `Owner` and requires hardware `BiometricPrompt` or screen lock / per-profile PIN verification.
- **Standalone APK External AI Endpoint:** Unless you deploy your own `server.ts` instance with `GEMINI_API_KEY` and update `CHITTI_AI_ENDPOINT`, standalone APKs built from exported code rely cleanly on offline local controls.
- **JVM Memory Lifecycle:** Clearing sensitive UI/session state drops active Kotlin/JS object references cleanly; physical memory reclamation timing is governed by the Android Runtime (ART) / JavaScript garbage collector.

## 3. Build Environment Limitation
- This AI Studio workspace lacks JDK 17 and the Android SDK (`platforms;android-36`). Compile `app-debug.apk` using `.github/workflows/android.yml` or Android Studio.
