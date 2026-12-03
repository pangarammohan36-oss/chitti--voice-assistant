# CHITTI AI — Unified Android Voice Assistant & Health Engine

**Product:** CHITTI AI (`com.chitti.assistant`)  
**Founder, Owner & CEO:** **RAMMOHAN PANGA** (`"My Founder, Owner and CEO is RAMMOHAN PANGA."`)  
**Target Device & OS Profile:** **HMD Vibe2 5G** — **Android 16 (`compileSdk 36`, `targetSdk 36`, `minSdk 26`)**, AGP `8.9.1`, Gradle `8.11.1`, Kotlin `2.0.20`, Jetpack Compose BOM `2024.09.03`, JDK `17`.

CHITTI is an independent, privacy-first native Android AI voice assistant, local command engine, phone controller, and background device health monitor owned and controlled solely by **RAMMOHAN PANGA**. External AI (such as Gemini) is strictly optional and replaceable behind `ExternalAiProvider` with zero direct Android permissions, zero API keys stored in the APK, and full offline execution for local commands.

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

## Build APK Using Only an Android Phone (No PC Required)
This repository includes the full Gradle Wrapper (`gradlew`, `gradle/wrapper/gradle-wrapper.jar`) and `.github/workflows/android.yml` targeting Android 16 (`API 36`):

1. Download **`CHITTI-COMPLETE-ANDROID-PROJECT.zip`** and extract it using the Android **Files** app.
2. Open Chrome on your phone, sign in to `https://github.com`, and create a repository on branch `main`.
3. Upload the extracted root contents (`app/`, `gradle/`, `.github/`, `build.gradle.kts`, `settings.gradle.kts`, `gradle.properties`, `gradlew`, `gradlew.bat`, `README.md`, `docs/`) to the repository root.
4. Open the **Actions** tab, select **CHITTI Android Debug Build**, and tap **Run workflow**.
5. Download the **`chitti-debug-apk`** artifact, extract `app-debug.apk`, and install it on your **HMD Vibe2 5G**.

Full step-by-step phone instructions: `docs/BUILD_APK_GUIDE.md` & `docs/INSTALLATION_GUIDE.md`.

## Build Locally in Android Studio / Terminal (Optional PC)
```bash
chmod +x gradlew
./gradlew testDebugUnitTest lintDebug assembleDebug
```
Output APK: `app/build/outputs/apk/debug/app-debug.apk`

## Complete Documentation Index
- `docs/INSTALLATION_GUIDE.md` — Phone APK installation, Android 16 restricted settings, and verification steps
- `docs/BUILD_APK_GUIDE.md` — Step-by-step phone-only GitHub Actions APK build guide
- `docs/PROJECT_STRUCTURE.md` — Directory, package, and module breakdown
- `docs/FEATURE_CATALOGUE.md` — Reconciled baseline `F-001`–`F-130` register (see `docs/FEATURE_MATRIX_429.md` for `F001`–`F429`)
- `docs/FEATURE_IMPLEMENTATION_STATUS.md` — Honest feature counts, implemented vs planned status, and missing 429 spec disclosure
- `docs/PRIVACY_POLICY.md` — Non-negotiable ultra privacy policy (Banking/UPI, OTP, Photo/Document, Voice, RAM-only)
- `docs/PRIVACY_AND_DATA_FLOW_AUDIT.md` — Nine-surface audit matrix & Owner-vs-Provider separation diagram
- `docs/SECURITY_AUDIT.md` — Complete security audit (`SECURITY_AUDIT_AND_POC_REPORT.md` companion)
- `docs/PERMISSIONS_EXPLANATION.md` — Every declared and omitted Android permission explained
- `docs/GEMINI_INTEGRATION_GUIDE.md` — Optional replaceable `ExternalAiProvider` boundary & zero-control guarantees
- `docs/API_CONFIGURATION_GUIDE.md` — Server-side API keys, quotas, billing, and standalone APK vs AI Studio Preview
- `docs/TEST_REPORT.md` — Honest Executed vs **NOT TESTED** verification breakdown
- `docs/KNOWN_LIMITATIONS.md` — Android OS restrictions, Android 16 / OEM caveats, and Restricted Settings
- `docs/CHANGELOG.md` — Full version & security changelog
