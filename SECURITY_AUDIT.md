# CHITTI AI — Security Audit & Verification Report

*(Companion & consolidated summary alongside `docs/SECURITY_AUDIT_AND_POC_REPORT.md`.)*

## 1. Architecture Ownership & Zero-Backdoor Posture
- **Founder, Owner & CEO:** **RAMMOHAN PANGA** (`CHITTI AI`, `com.chitti.assistant`).
- CHITTI contains **zero** embedded advertising SDKs, analytics trackers, crash-uploaders, hidden telemetry, remote command backdoors, or hardcoded API/signing secrets.
- Release builds enable R8 (`isMinifyEnabled = true`, `isShrinkResources = true`) and strip verbose/debug logs via `app/proguard-rules.pro` and `SafeLogger.kt`.

## 2. Security Controls Audited in Source Code

| Audit Control | Verification Scope | Status |
|---|---|---|
| **Banking/UPI Zero-Access Shield** | Package-level fail-closed gate in `SafetyManager.SENSITIVE_PACKAGE_BLOCKLIST` + `PrivacyFirewall.evaluateAccessibilityAccess` runs **before** reading any `AccessibilityNodeInfo`; financial SMS & notification filters drop OTP/UPI/bank alerts. | **PASS (Static)** / **NOT TESTED (Device)** |
| **Owner Control & Anti-Override** | `ExternalAiProvider.kt` (`ExternalAiProposalValidator`), `CommandRouter`, `SafetyManager.containsSecurityOverrideAttempt`, `ProfileManager.canElevateToOwner` (voice alone never trusted as auth), and `server.ts` HTTP `422` guard. | **PASS (Static + Server)** / **NOT TESTED (Android JVM)** |
| **Biometric & Salted PBKDF2 PIN Isolation** | `ProfileManager.kt` stores per-`profileId` salted `PBKDF2WithHmacSHA256` (65,536 iterations) hashes paired with Android `BiometricPrompt`. | **PASS (Static)** / **NOT TESTED (Android JVM/Device)** |
| **APK Signing Certificate Inspection** | `AppSignatureVerifier.kt` + `AppSignatureVerifierTest.kt` compute SHA-256 certificate digests via `PackageManager.GET_SIGNING_CERTIFICATES` cleanly with zero private signing keys in repo. | **PASS (Static)** / **NOT TESTED (Android JVM/Device)** |
| **Android Keystore Cryptography** | `KeystoreCryptoBox.kt` generates non-exportable 256-bit `AES/GCM/NoPadding` keys inside `AndroidKeyStore` with random 12-byte GCM IVs per operation. | **PASS (Static)** / **NOT TESTED (Device Keystore)** |
| **Transport & Server Boundary** | `usesCleartextTraffic="false"`, `network_security_config.xml` (system CAs only), `OnlineInfoProvider.validateHttpsEndpoint`, `server.ts` `64kb` body cap & `2,000`-char prompt validation. | **PASS (Static + Live Server)** |
| **Backup & Exported Surface Lock** | `android:allowBackup="false"`, `backup_rules.xml`, `data_extraction_rules.xml`, `FLAG_IMMUTABLE` package-scoped `PendingIntent` in `MessagingDispatcher.kt`, `RECEIVER_NOT_EXPORTED` receivers. | **PASS (Static)** |
| **Dependency & Secret Scan** | `bun audit`: **0 vulnerabilities** across 261 npm packages; static grep scan confirmed zero API keys or `READ_MEDIA_*`/`READ_EXTERNAL_STORAGE`/`QUERY_ALL_PACKAGES` in APK manifest/source. | **PASS (Executed in Workspace)** |

## 3. Honest Execution Disclosure
- Workspace TypeScript build, `tsc --noEmit` lint, `npm test` (`tsx --test tests/*.test.ts`), `bun audit`, ZIP integrity (`testzip()`), and live Express server endpoint checks executed and passed.
- `./gradlew testDebugUnitTest`, `./gradlew lintDebug`, `./gradlew assembleDebug`, and physical multi-device Android testing (phones and tablets across Android 8.0–16) are **NOT TESTED** in this container due to missing JDK 17 / Android SDK / test hardware.
