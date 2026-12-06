# CHITTI AI — Unified Android Assistant & Cross-Platform Companion

**Product:** CHITTI AI (`com.chitti.assistant`)  
**Founder, Owner & CEO:** **RAMMOHAN PANGA** (`"My Founder, Owner and CEO is RAMMOHAN PANGA."`)  
**Android Compatibility:** Broad multi-OEM support across Android phones & tablets (**`minSdk 26` / Android 8.0 through `targetSdk 36` / Android 16**, universal ABIs, including Pixel, Samsung, Xiaomi, OnePlus/Oppo, Vivo, Motorola, Nothing, HMD Vibe2 5G) — AGP `8.9.1`, Gradle `8.11.1`, Kotlin `2.0.20`, Compose BOM `2024.09.03`, JDK `17`.  
**Laptop / Desktop Support:** Honest standalone **`laptop-companion/`** React + Express + TypeScript web & Node.js companion for Windows, macOS, and Linux (`directPhoneControl: false`).

CHITTI is an independent, privacy-first personal AI voice assistant, local command engine, phone controller, and background device health monitor owned and controlled solely by **RAMMOHAN PANGA**. External AI (such as Gemini) is strictly optional and replaceable behind `ExternalAiProvider` with zero direct Android permissions, zero API keys stored in the APK, and full offline execution for local commands.

## Core Security & Privacy Guarantees
- **Banking / UPI Explicit-Open Rule (Fail-Closed Post-Open):** CHITTI may **open** a banking or UPI app **only when explicitly requested** by the user via Launcher (`AppDiscoveryManager`). Immediately after opening, Accessibility node reading/tapping/scrolling, notification capture, SMS/transaction inspection, screenshots, and external AI transmission **fail closed** (`PrivacyFirewall`, `SafetyManager`).
- **No Broad Media/Storage Scanning:** Photos, videos, and documents are accessed only through explicit user selection via Android **Photo Picker (`PickVisualMedia`)** and **Storage Access Framework (`OpenDocument`)**.
- **In-Memory Session Lifecycle:** Active transcripts, drafts, temporary picker URIs, and private sender tokens are dropped cleanly on STOP, privacy toggle, profile switch, and background exit (underlying JVM memory reclamation is managed by Android's garbage collector).

## Architecture Overview

```text
RAMMOHAN PANGA (Official Founder, Owner & CEO)
  └─> Hardware Biometric / PIN Confirmation (Voice recognition alone is NEVER secure auth)
        └─> CHITTI Local Core Controller (IntentUnderstandingEngine, CommandRouter, ProfileManager,
              PrivacyFirewall [Fail-Closed], SafetyManager, DeviceController, AppDiscoveryManager)
                ├─> Local / Offline Tasks (Zero API Key, Zero Internet Required)
                └─> Optional ExternalAiProvider (Normal Online Mode ONLY, server-side Gemini proxy,
                      ZERO Accessibility/Mic/Contacts/SMS/Banking permissions, proposals validated locally)
```

## Build Android APK Using Phone or PC
This repository includes the full Gradle Wrapper (`gradlew`, `gradle/wrapper/gradle-wrapper.jar`) and `.github/workflows/android.yml` (`compileSdk 36` / `targetSdk 36`):

1. Download and extract **`CHITTI-COMPLETE-ANDROID-PROJECT.zip`**.
2. Upload the Android root contents (`app/`, `gradle/`, `.github/`, `build.gradle.kts`, `settings.gradle.kts`, `gradle.properties`, `gradlew`, `gradlew.bat`, `README.md`, `docs/`) to a GitHub repository on branch `main`.
3. Open **Actions -> CHITTI Android Debug Build -> Run workflow**.
4. Download the **`chitti-debug-apk`** artifact, extract `app-debug.apk`, and install on any supported Android 8.0–16 phone or tablet.

Or build locally in Android Studio / CLI:
```bash
chmod +x gradlew
./gradlew testDebugUnitTest lintDebug assembleDebug
```
Output APK: `app/build/outputs/apk/debug/app-debug.apk`

## Run Laptop Companion (Windows, macOS, Linux)
```bash
cd laptop-companion
npm install
npm run lint
npm test
npm run dev
```
Open `http://localhost:3000`. See `docs/LAPTOP_COMPANION_GUIDE.md` for details.

## Complete Documentation Index
- `docs/ANDROID_COMPATIBILITY_MATRIX.md` — API 26–36, tablet/foldable layout, OEM notes & hardware fallbacks
- `docs/LAPTOP_COMPANION_GUIDE.md` — Windows/macOS/Linux browser & Node.js companion setup and boundaries
- `docs/INSTALLATION_GUIDE.md` — Phone & tablet APK installation, Android 13–16 restricted settings, and verification
- `docs/BUILD_APK_GUIDE.md` — Step-by-step phone-only GitHub Actions APK build guide
- `docs/PROJECT_STRUCTURE.md` — Directory, package, and module breakdown (Android + Laptop Companion)
- `docs/FEATURE_CATALOGUE.md` & `docs/FEATURE_MATRIX_429.md` — Feature register & implementation breakdown
- `docs/FEATURE_IMPLEMENTATION_STATUS.md` — Honest feature counts, implemented vs planned status, and missing 429 spec disclosure
- `docs/PRIVACY_POLICY.md` & `docs/PRIVACY_AND_DATA_FLOW_AUDIT.md` — Privacy architecture & nine-surface audit
- `docs/SECURITY_AUDIT.md` & `docs/SECURITY_AUDIT_AND_POC_REPORT.md` — Security & safeguard verification
- `docs/PERMISSIONS_EXPLANATION.md` — Every declared and omitted Android permission explained
- `docs/GEMINI_INTEGRATION_GUIDE.md` & `docs/API_CONFIGURATION_GUIDE.md` — Optional `ExternalAiProvider` boundary
- `docs/TEST_REPORT.md` — Honest Executed vs **NOT TESTED** verification breakdown
- `docs/KNOWN_LIMITATIONS.md` & `docs/KNOWN_LIMITATIONS_AND_OEM_GUIDE.md` — Android OS & OEM notes
- `docs/CHANGELOG.md` — Full version & compatibility changelog
