# CHITTI AI — Unified Android Voice Assistant & Health Engine

CHITTI (`com.chitti.assistant`) is a privacy-first native Android AI voice assistant, phone controller, and transparent background health monitor built with Kotlin, Jetpack Compose, WorkManager, and Material 3 (`compileSdk 34`, `targetSdk 34`, `minSdk 26`, AGP `8.5.2`, Gradle `8.7`, Kotlin `2.0.20`, Compose BOM `2024.09.03`).

## Architecture Overview

```
CHITTI App Setup ─▶ User Enables Monitoring ─▶ Permission & Privacy Check ─▶ Health Scheduler (WorkManager 15m)
                                                                                       │
   ┌───────────────────────────────────────────────────────────────────────────────────┘
   ▼
Periodic Health Worker ─▶ Collect Permitted Metrics (Battery/Thermal/RAM/Storage/Network)
   │
   ▼
Health Analysis Engine ─▶ Problem Detected? ─┬─ Yes ─▶ Local Health Notification + Update Dashboard
                                             └─ No  ─▶ Update Health Dashboard ─▶ Wait Next Window
```

### Core Modules
- **Core & Command Pipeline (`core/`, `nlu/`):** `CommandRouter`, `IntentUnderstandingEngine`, `ResponseEngine`, and `LocalAssistantResponder` process English, Telugu (`te-IN`), and Tanglish commands offline first, with optional strict-privacy-gated online AI conversation (`OnlineInfoProvider`).
- **Voice Engine (`voice/`):** Real Android `SpeechRecognizer` + `TextToSpeech` with **Classic AI**, **Girl AI**, and **Boy AI** personas, microphone permission explanations, and immediate **STOP / Cancel**.
- **Phone Health Monitoring (`monitoring/`):** Modular `BatteryMonitor`, `ThermalMonitor` (API 29+), `StorageMonitor`, `NetworkMonitor` (`TrafficStats` + `NetworkStatsManager` when permitted), `AppUsageMonitor` (`UsageStatsManager`), and `DeviceHealthMonitor` (`HealthAnalysisEngine`).
- **Transparent Background Monitoring (`background/`):** `HealthScheduler` (`WorkManager` 15-minute minimum periodic interval), `HealthWorker` (throttled local warnings via `NotificationChannel`), and opt-in `BootRecoveryReceiver` (`BOOT_COMPLETED` recovery only if user explicitly enabled monitoring).
- **Phone & App Control (`execution/`, `accessibility/`, `notifications/`):** Dynamic Play Store & System app discovery (`AppDiscoveryManager` with icon `LruCache`, App Info, owner-confirmed `ACTION_DELETE` uninstall), safe settings/flashlight/`WRITE_SETTINGS`-guarded brightness (`DeviceController`), optional `ChittiAccessibilityService` with explicit consent onboarding, and optional OTP/banking-filtered `ChittiNotificationListenerService`.
- **Privacy & Security (`privacy/`, `profiles/`, `core/safety/`):** `PermissionManager`, `PrivacyController`, `SafetyManager` (OTP/PIN/password blocker), Biometric/PIN confirmation gate (`ProfileManager`), and `NonSensitivePreferences` (zero transcripts, audio, contacts, or PII saved).

## Build APK Using Only an Android Phone (No PC Required)
This repository includes a complete Gradle Wrapper (`gradlew`, `gradle/wrapper/gradle-wrapper.jar`) and GitHub Actions workflow (`.github/workflows/android.yml`) that builds `app-debug.apk`:

1. Download **`CHITTI-COMPLETE-ANDROID-PROJECT.zip`** and extract it using the Android **Files** app.
2. Open Chrome on your phone, sign in to `https://github.com`, and create a repository on branch `main`.
3. Upload the extracted root contents (`app/`, `gradle/`, `.github/`, `build.gradle.kts`, `settings.gradle.kts`, `gradle.properties`, `gradlew`, `gradlew.bat`, `README.md`, `docs/`) to the repository root.
4. Open the **Actions** tab, choose **CHITTI Android Debug Build**, and tap **Run workflow** (or push to `main`).
5. Download the **`chitti-debug-apk`** artifact, extract it, and install `app-debug.apk`.

## Build Locally in Android Studio / Terminal (Optional PC)
```bash
chmod +x gradlew
./gradlew testDebugUnitTest lintDebug assembleDebug
```
Output APK: `app/build/outputs/apk/debug/app-debug.apk`

## Reports & Documentation
- `docs/IMPLEMENTED_RESTRICTED_AND_UNTESTED_REPORT.md` — Module status, Android OS restrictions & Tests 1–10 breakdown
- `docs/PRIVACY_AND_DATA_FLOW_AUDIT.md` — Zero-persistence, notification/OTP filtering & security matrix
- `docs/TRACEABILITY_MATRIX.md` — Requirement-to-implementation traceability matrix
- `docs/ANDROID_ONLY_BUILD_AND_INSTALL.md` — Phone-only GitHub Actions APK build instructions
- `docs/KNOWN_LIMITATIONS_AND_OEM_GUIDE.md` — Android OEM & sideload Restricted Settings notes
