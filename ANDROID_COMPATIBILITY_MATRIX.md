# CHITTI AI — Multi-Device Android Compatibility Matrix

**Official Product:** CHITTI AI (`com.chitti.assistant`)  
**Founder, Owner & CEO:** RAMMOHAN PANGA  
**SDK Targets:** `minSdk = 26` (Android 8.0 Oreo) · `targetSdk = 36` · `compileSdk = 36` (Android 16)  
**Supported CPU ABIs:** Universal Pure Kotlin/Java APK (`arm64-v8a`, `armeabi-v7a`, `x86_64`, `x86` — no native `.so` filter restriction in `app/build.gradle.kts`)

CHITTI is built for broad compatibility across Android smartphones, foldables, and tablets—including HMD Vibe2 5G as one supported handset—without vendor lock-in.

## 1. Android OS Version & API-Tier Behavior
| Android Version (API) | Core Voice & UI | Speech Privacy Policy | Diagnostics & Pickers |
|---|---|---|---|
| **Android 13–16 (API 33–36)** | Full Compose UI + `enableEdgeToEdge()`, `POST_NOTIFICATIONS` runtime prompt, `FOREGROUND_SERVICE_MICROPHONE` | On-device `checkRecognitionSupport` locale check before Strict Privacy mic access | `PowerManager` thermal status; Android Photo Picker + SAF; sideloaded APKs require *App Info -> ⋮ -> Allow restricted settings* for optional Accessibility / Notification Listener |
| **Android 12 / 12L (API 31–32)** | Full Compose UI + `enableEdgeToEdge()`, Wake-Word opt-in via `createOnDeviceSpeechRecognizer` | On-device recognizer supported; warns clearly if selected language pack is absent | `PowerManager` thermal status (`API 29+`); Photo Picker backport via Play Services / `ACTION_GET_CONTENT` fallback |
| **Android 10–11 (API 29–30)** | Full Compose UI + Dark Theme, scoped `<queries>` package visibility (no `QUERY_ALL_PACKAGES`) | Strict Privacy blocks online speech when internet is active; offline text commands & offline audio supported | `PowerManager` thermal status (`API 29+`); OS panels (`Settings.Panel.ACTION_INTERNET_CONNECTIVITY`, `ACTION_VOLUME`) |
| **Android 8.0–9 (API 26–28)** | Supported baseline (`minSdk 26`) | Standard OS `SpeechRecognizer` gated in Strict Privacy while online | `ThermalMonitor` degrades gracefully to `"Not Supported (API < 29)"`; `BatteryMonitor` & `StorageMonitor` operate cleanly |

## 2. Screen Size, Density & Form-Factor Support
- **Compact & Standard Phones:** Edge-to-edge vertical `Column` fills viewport cleanly with `imePadding()`.
- **Tablets, Foldables & Landscape Screens:** Content column is constrained via `widthIn(max = 840.dp)` inside a top-centered `Box` (`VoiceAssistantScreen.kt`), preventing stretched unreadable cards or controls while keeping navigation bar spacing accessible.
- **Display & Density Independence:** Material 3 typography and vector icons scale smoothly across `mdpi` through `xxxhdpi` without bitmap asset distortion.

## 3. Manufacturer (OEM) Compatibility Notes
| OEM / UI Skin | Tested/Expected Behavior & Recommended User Settings |
|---|---|
| **Google Pixel (Stock Android)** | Reference Material 3 behavior; Photo Picker and on-device speech (`en-IN`/`en-US`) integrate directly. |
| **HMD / Nokia (incl. Vibe2 5G, MyUX / Android 14–16)** | Near-stock Android UX; enable *Allow restricted settings* on sideloaded APKs before toggling optional Accessibility or Notification Listener. |
| **Samsung (OneUI)** | Exempt CHITTI from *Sleeping / Deep sleeping apps* if using optional opt-in Wake-Word or 15-min WorkManager health checks. |
| **Xiaomi / Redmi / POCO (MIUI / HyperOS)** | May require *Autostart* + *No restrictions* in Battery Saver plus disabling *MIUI Optimization* prompt blocks during accessibility consent. |
| **OnePlus / Oppo / Realme (OxygenOS / ColorOS)** | Allow background activity & Auto-launch only if enabling optional Wake-Word or periodic WorkManager monitoring. |
| **Vivo / iQOO (FuntouchOS / OriginOS)** | Enable *Allow high background power consumption* only if Wake-Word foreground service is toggled ON. |
| **Motorola / Nothing OS** | Near-stock lifecycle behavior; disable Adaptive Battery sleep only when Background Health Monitoring is opted-in. |
| **Wi-Fi-Only Android Tablets** | `AndroidManifest.xml` declares `telephony`, `camera.flash`, and `microphone` with `android:required="false"`. `MessagingDispatcher` detects missing telephony (`FEATURE_TELEPHONY`) and `DeviceController` checks `FEATURE_CAMERA_FLASH` with clear graceful error messages instead of crashing. |
