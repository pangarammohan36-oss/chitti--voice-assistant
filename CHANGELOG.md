# CHITTI AI — Changelog

## v0.2.0-android16 (Current Release)
- **Target Device & Android 16 Upgrade (HMD Vibe2 5G):** Updated `compileSdk = 36`, `targetSdk = 36`, `versionCode = 2`, `versionName = "0.2.0-android16"`, AGP `8.9.1`, Gradle Wrapper `8.11.1`, and `.github/workflows/android.yml` (`android-actions/setup-android@v3` installing `platforms;android-36` and `build-tools;36.0.0`) while preserving `com.chitti.assistant`.
- **Owner Control & Gemini Separation:** Added `ExternalAiProvider.kt` (`ExternalAiProposalValidator`, `OfflineDisabledAiProvider`), Owner confirmation locks on security-lowering actions, anti-override prompt-injection rejection (`SafetyManager.containsSecurityOverrideAttempt`, `CommandRouter`, `server.ts` HTTP `422`), `ProfileManager.canElevateToOwner` (enforcing voice alone != secure auth), and `OwnerControlAndAiSeparationTest.kt`.
- **APK Signature Inspection & Assets:** Added `AppSignatureVerifier.kt` + `AppSignatureVerifierTest.kt` (`PackageManager.GET_SIGNING_CERTIFICATES` SHA-256 verification without private keys), wired `DeviceDiagnostics.verifyApkSignature()`, and added `app/src/main/assets/chitti_architecture_manifest.json`.
- **Complete Documentation Suite:** Added `INSTALLATION_GUIDE.md`, `BUILD_APK_GUIDE.md`, `PROJECT_STRUCTURE.md`, `FEATURE_IMPLEMENTATION_STATUS.md`, `PRIVACY_POLICY.md`, `SECURITY_AUDIT.md`, `PERMISSIONS_EXPLANATION.md`, `GEMINI_INTEGRATION_GUIDE.md`, `API_CONFIGURATION_GUIDE.md`, `TEST_REPORT.md`, `KNOWN_LIMITATIONS.md`, and `CHANGELOG.md`.
- **Preview ZIP Download Reliability:** Switched Preview primary **Download ZIP** action to client-side verified `Blob` assembly (`src/chittiZipBase64.ts`) to bypass Cloud Run mobile cookie-check HTML redirects.

## v0.1.0-phase2
- Implemented **RAMMOHAN PANGA** official Founder/Owner/CEO identity across Android, Web, and Server (`"My Founder, Owner and CEO is RAMMOHAN PANGA."`).
- Added fail-closed Pre-Scan Banking/UPI Accessibility shield, expanded financial Notification filter, non-financial `SmsInboxReader`, user-authorized Photo & SAF Document Pickers (`PickVisualMedia`, `OpenDocument`), `KeystoreCryptoBox` AES-256-GCM, per-profile salted `PBKDF2WithHmacSHA256` PIN isolation, 2-step Compound Commands, Emergency `112` Dialer preview, and reconciled 429-Feature Matrix (`docs/FEATURE_MATRIX_429.md`).
