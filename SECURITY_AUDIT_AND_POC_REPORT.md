# CHITTI AI — Comprehensive Security Audit & Verification Report

## 1. Security Summary
CHITTI AI combines restored user-requested device controls (`CALL_PHONE`, `SEND_SMS`, non-financial `READ_SMS`, WhatsApp handoff, Voice/Wake-Word, Photo Picker, App Control, Health Monitoring, and stateless External AI) with defense-in-depth fail-closed privacy and anti-hacking controls.

All checks are separated transparently below between checks **executed in this workspace** and Android/device checks marked **NOT TESTED** because this container does not include JDK 17, Android SDK, or a physical Android handset. Absolute security guarantees ("100% unhackable") are never claimed.

---

## 2. 19-Point Security & Privacy Audit Matrix

| # | Control Area | Implementation Verified in Source | Verification Status |
|---|---|---|---|
| 1 | **Least-Privilege Permissions** | Just-in-time runtime prompts for `RECORD_AUDIO`, `READ_CONTACTS`, `CALL_PHONE`, `SEND_SMS`, `READ_SMS`. Broad media storage (`READ_MEDIA_*`, `READ_EXTERNAL_STORAGE`), `QUERY_ALL_PACKAGES`, and `READ_CALL_LOG` are absent. | **PASS (Static)** / **NOT TESTED (Device)** |
| 2 | **Protected Banking, UPI & OTP Shield (Zero Node Traversal)** | `ChittiAccessibilityService.evaluateWindowSafety` runs `PrivacyFirewall` package gate **before** scanning any window node (`0` node traversal on financial/unknown/user-blocked apps); `ChittiNotificationListenerService` extracts `EXTRA_TITLE` + `EXTRA_BIG_TEXT` + `EXTRA_SUB_TEXT` before filtering; `SafetyManager` covers 18+ additional Indian bank/UPI/broker packages. | **PASS (Static)** / **NOT TESTED (Android JVM/Device)** |
| 3 | **Fail-Closed Non-Financial SMS Reader** | `SmsInboxReader.kt` limits reads to 5 recent SMS in volatile RAM, running `SmsPrivacyFilter` before any UI/TTS exposure so financial/OTP alerts are dropped before return. | **PASS (Static)** / **NOT TESTED (Android JVM/Device)** |
| 4 | **User-Confirmed Calling, Emergency 112 & SMS Preview** | `ConfirmationDialogCard` previews recipient + message body (`BiometricGate` + primary **Confirm & Call** / **Confirm & Send SMS** + secondary **Open Dialer** / **Messages Draft**). Emergency `112` opens an explicit Dialer confirmation card (`0` silent dialing). | **PASS (Static)** / **NOT TESTED (Device)** |
| 5 | **User-Authorized Photo & SAF Document Pickers Only** | `ActivityResultContracts.PickVisualMedia` (`MEDIA_ONLY`) + `OpenDocument` (`DOCUMENT_ONLY`) gated by `PhotoVideoAccessGuard` (`MediaPrivacyManager.kt`). Rejects executables (`.apk`/`.exe`), holds single RAM handle cleared on switch/stop/background, never persists URIs or uploads to External AI. | **PASS (Static + Web UI)** / **NOT TESTED (Device)** |
| 6 | **Network Speech Recognition Consent Gate** | `SpeechPrivacyPolicy.UseStandardRecognizer.mayUseNetwork` + `SpeechManager.NetworkAuthorizationRequired` pause network-based OS speech recognition until user confirms explicit disclosure for the active session. | **PASS (Static)** / **NOT TESTED (Android JVM/Device)** |
| 7 | **Exported Component Protection** | Only launcher `MainActivity` is `exported="true"`. `ChittiAccessibilityService` requires `BIND_ACCESSIBILITY_SERVICE`; `ChittiNotificationListenerService` requires `BIND_NOTIFICATION_LISTENER_SERVICE`; `WakeWordForegroundService` is `exported="false"`. | **PASS (Manifest Inspection)** |
| 8 | **Safe PendingIntents & Broadcasts** | `MessagingDispatcher.sendDirectSms` builds package-scoped intents (`setPackage(packageName)`) with `PendingIntent.FLAG_IMMUTABLE`. Local receivers registered with `RECEIVER_NOT_EXPORTED`. | **PASS (Static)** / **NOT TESTED (Device)** |
| 9 | **Android Keystore Cryptography** | `KeystoreCryptoBox.kt` generates non-exportable 256-bit `AES/GCM/NoPadding` keys inside `AndroidKeyStore` with randomized 12-byte GCM IVs per seal (zero hardcoded keys/IVs). | **PASS (Static)** / **NOT TESTED (Device Keystore)** |
| 10 | **Per-Profile Salted PBKDF2 PIN Isolation** | `ProfileManager.kt` stores isolated per-`profileId` salted `PBKDF2WithHmacSHA256` credentials (`PinCredential` map), preventing PIN reuse or overwrite across Owner and Family profiles. | **PASS (Static)** / **NOT TESTED (Android JVM)** |
| 11 | **RBAC & Volatile Context Per-User Isolation** | `ProfileManager.kt` scopes `ConversationContext` and RAM notes per profileId; `Unknown / Guest` is blocked from `CALL`, `MESSAGE_HANDOFF`, `READ_SMS`, `OPEN_SETTINGS`, `PICK_DOCUMENT`, and `PHOTO_VIDEO_PICKER`. Switching profiles wipes visible UI drafts, transcripts, and media handles (`AssistantViewModel.switchProfile`). | **PASS (Static + Web UI)** / **NOT TESTED (Android JVM)** |
| 12 | **Transport Security (HTTPS Only)** | `android:usesCleartextTraffic="false"`, `network_security_config.xml` (cleartext disabled + system CAs only), and `OnlineInfoProvider.validateHttpsEndpoint` rejecting non-`https://` URLs. | **PASS (Static)** / **NOT TESTED (Device Network)** |
| 13 | **Server-Side AI & Zero Secrets in APK** | Zero API keys or AI provider SDKs embedded in Android APK; server-side `@google/genai` runs exclusively in `server.ts` using `process.env.GEMINI_API_KEY`. | **PASS (Static Scan)** |
| 14 | **Stateless External AI & Strict Privacy Lockdown** | `Strict Privacy Mode` (`true` default) unconditionally denies outbound AI/Web requests in `PrivacyFirewall`, `OnlineInfoProvider`, and `server.ts` (`403`). External AI attaches `history = []` and displays `[External AI Active]` badge. | **PASS (Static + Server/Web)** |
| 15 | **Zero Disk PII & Backup Exclusion** | `android:allowBackup="false"`, `backup_rules.xml`, `data_extraction_rules.xml`. `NonSensitivePreferences` stores UI toggles and safe package names only, actively scrubbing legacy health keys. | **PASS (Static)** |
| 16 | **Safe Non-PII Logging & R8** | `SafeLogger.kt` omits transcripts, contacts, phone numbers, SMS bodies, and prompts. ProGuard/R8 strips verbose logs on release builds. | **PASS (Static)** |
| 17 | **Web Companion & Server Validation** | Express `64kb` body cap, `2,000`-char prompt validation, sensitive regex blocker, TypeScript compile + ESLint (`npm run build`, `npm run lint`). | **PASS (Executed Build & Lint)** |
| 18 | **Dependency Vulnerability Audit** | `bun audit` executed across workspace npm packages. | **PASS (`0 vulnerabilities found`)** |
| 19 | **CHITTI Owner Control, Replaceable External AI Separation & Anti-Override Guard** | `ExternalAiProvider.kt`, `ExternalAiProposalValidator`, `OfflineDisabledAiProvider`, `PrivacyFirewall.evaluateExternalAiResponse`, `PrivacyFirewall.evaluateOwnerSecurityChange`, `SafetyManager.containsSecurityOverrideAttempt`, `ProfileManager.canElevateToOwner` (voice alone never trusted), Owner confirmation gates in `AssistantViewModel.kt`, and `/api/assistant/chat` `422` + architecture headers in `server.ts`. | **PASS (Static + Server/Web)** / **NOT TESTED (Android JVM/Device)** |

---

## 3. Executed Checks vs Not Tested Checks

### Executed in This Environment
- **`bun audit`**: Returned `No vulnerabilities found` across npm dependencies.
- **Static Secret & Permission Scan**: Confirmed zero hardcoded API keys/secrets in source, zero `READ_MEDIA_*` / `READ_EXTERNAL_STORAGE` / `MANAGE_EXTERNAL_STORAGE` / `QUERY_ALL_PACKAGES` permissions, cleartext HTTP blocked, and `KeystoreCryptoBox` randomized GCM IV generation.
- **Web Build & Lint (`npm run build` / `npm run lint`)**: Verified compilation and static lint across `server.ts` and `src/App.tsx`.
- **ZIP Archive Integrity Check**: Verified 110-file `CHITTI-COMPLETE-ANDROID-PROJECT.zip` & `src/chittiZipBase64.ts` synchronization, `PK\x03\x04` header, `gradlew` (`0755`), and Python `zipfile.ZipFile.testzip() is None`.

### NOT TESTED in This Environment (Requires GitHub Actions CI or Android Studio + Physical Device)
- `./gradlew testDebugUnitTest` (including `OwnerControlAndAiSeparationTest.kt` and `AppSignatureVerifierTest.kt`) — **NOT TESTED** (container lacks JDK 17 / Android SDK)
- `./gradlew lintDebug` — **NOT TESTED** (container lacks JDK 17 / Android SDK)
- `./gradlew assembleDebug` — **NOT TESTED** (container lacks JDK 17 / Android SDK)
- Physical Android device verification (live SIM `ACTION_CALL`, `SmsManager` `SEND_SMS`, `READ_SMS` carrier inbox filtering, `AndroidKeyStore` hardware seal/unseal, Accessibility pre-scan isolation, Wake Word mic foreground service, NotificationListener, Photo & SAF Document Pickers) — **NOT TESTED**
