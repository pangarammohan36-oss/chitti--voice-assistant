# CHITTI Privacy & Data-Flow Audit (Phase 2 Ultra Privacy Hardening)

## 1. Zero-Persistence & Zero-Transmission Rules
CHITTI NEVER stores to disk or transmits to any database, analytics platform, crash logger, or cloud server:
- Bank account or UPI details, PINs, passwords, OTPs, card numbers, IFSC codes, Aadhaar/PAN IDs, or authentication codes
- Private messages, SMS contents, contact lists, phone numbers, or call logs
- Photos, videos, PDFs, private documents, emails, or private screen contents
- Microphone audio recordings, conversation transcripts, or notification summaries
- Device health/monitoring summaries, alert cooldown timestamps, or app usage statistics snapshots (live in volatile RAM only; zero DataStore persistence)

## 2. Nine-Surface Audit Matrix

| Surface | Current Implemented State (Phase 2) | Technical Control Enforced |
| :--- | :--- | :--- |
| **1. Permissions** | `RECORD_AUDIO`, `ACCESS_NETWORK_STATE`, `INTERNET`, `READ_CONTACTS`, **`CALL_PHONE`, `SEND_SMS`, `READ_SMS`**, `FOREGROUND_SERVICE`, `FOREGROUND_SERVICE_MICROPHONE`, `POST_NOTIFICATIONS`, `RECEIVE_BOOT_COMPLETED`, `REQUEST_DELETE_PACKAGES`, plus opt-in special access (`PACKAGE_USAGE_STATS`, `WRITE_SETTINGS`, `BIND_ACCESSIBILITY_SERVICE`, `BIND_NOTIFICATION_LISTENER_SERVICE`). **Broad media storage permissions (`READ_MEDIA_IMAGES`, `READ_MEDIA_VIDEO`, `READ_EXTERNAL_STORAGE`) remain NOT declared.** | Runtime permissions requested just-in-time. Calls offer confirmed `ACTION_CALL` + `"Open Dialer"` (`ACTION_DIAL`); SMS offers recipient/message preview + confirmation via `SmsManager` (`PendingIntent.FLAG_IMMUTABLE` scoped to package) or `"Messages Draft"` (`ACTION_SENDTO`); `READ_SMS` reads max 5 recent non-financial SMS in RAM via fail-closed `SmsPrivacyFilter` (drops bank/UPI/OTP alerts). Photos/videos use `ActivityResultContracts.PickVisualMedia` on explicit request. Optional hardware features marked `required="false"`. |
| **2. Network Requests** | `PrivacyFirewall` + `ConnectivityObserver` + `OnlineInfoProvider` + `network_security_config.xml` + `server.ts` | Centralized **default-deny `PrivacyFirewall.evaluateNetworkRequest`**. `usesCleartextTraffic="false"` and `network_security_config.xml` block cleartext HTTP globally and trust system CAs only; `OnlineInfoProvider.validateHttpsEndpoint` validates `https://` before opening sockets. **Strict Privacy Mode (`true` by default) unconditionally blocks ALL CHITTI-initiated external requests**. In Normal Online Mode, AI chat is **stateless single-turn (`history = []`)** and blocks OTPs, PINs, passwords, banking/UPI/transaction/bank-SMS details, and personal-phone-data references on Android and `server.ts`. External AI replies carry a visible `[External AI Active]` badge in the UI. |
| **3. Speech Services** | `SpeechPrivacyPolicy` + `SpeechManager` + `WakeWordForegroundService` | API 31+ uses `createOnDeviceSpeechRecognizer`; API 33+ verifies locale support via `checkRecognitionSupport`; never falls back silently to cloud STT. When OS network-based speech recognition is the only available route in Normal Online Mode, `SpeechManager` emits `NetworkAuthorizationRequired` and pauses until the user explicitly confirms session disclosure. `WakeWordForegroundService` stops immediately whenever `strictPrivacyMode == true` and clears transient audio text buffers on stop/background without saving voice recordings or transcripts. |
| **4. Accessibility & Notifications** | Optional `ChittiAccessibilityService` + `PrivacyFirewall`; Optional `ChittiNotificationListenerService` + `NotificationPrivacyFilter` | Both OFF by default and halted under `strictPrivacyMode == true`. Accessibility requires `userCommanded == true`, fails closed if package/screen is unidentified or financial/UPI/banking-related (expanded bank packages, URLs, balances, masked `a/c xx...`, UPI refs), blocks sensitive inputs, and blocks payment-button taps. Notifications use an explicit **default-deny package allowlist**, drop hidden/ambiguous senders, drop OTP/banking/bank-SMS/transaction alerts even on SMS apps, suppress RAM-only `privateContactTokensRam`, cap at 15 volatile RAM items, and wipe immediately on disable/backgrounding. |
| **5. Logs** | `SafeLogger.kt` + `proguard-rules.pro` | `SafeLogger` logs component + event codes only. User speech, transcripts, AI prompts/replies, notifications, bank SMS, usage durations, phone numbers, and contact names are never logged. R8 strips debug logs in release builds. |
| **6. Backups** | `AndroidManifest.xml`, `backup_rules.xml`, `data_extraction_rules.xml` | `android:allowBackup="false"` and explicit `<exclude>` rules block cloud backup and device-to-device transfer. |
| **7. Temporary Memory** | `ConversationContext`, `PhotoVideoAccessGuard`, `SmsPrivacyFilter`, `ChittiNotificationListenerService`, `privateContactTokensRam`, `AssistantUiState`, `HealthWorker.lastAlertEpochMsRam` | Contacts, non-financial SMS previews, drafts, transcripts, single user-picked `TempMediaSelectionUi`, notification summaries, private-contact suppression tokens, and health alert cooldowns live in volatile RAM only; cleared on `STOP`, `Cancel`, Strict Privacy ON, feature toggle OFF, `Clear RAM`, `MainActivity.onStop()` -> `onActivityBackgrounded()`, and `ViewModel.onCleared()`. `PhotoVideoAccessGuard` never permits external AI photo/video uploads. |
| **8. Third-Party Libraries** | Android APK: AndroidX (`core`, `fragment`, `biometric`, `datastore-preferences`), Compose BOM, Kotlin Coroutines, JUnit; Server Proxy (`server.ts`): `@google/genai` | Zero Firebase, Crashlytics, Analytics, AdMob, or embedded API keys in the Android APK. All AI generation runs server-side in `server.ts`. `bun audit` verified 0 dependency vulnerabilities across 261 npm packages. |
| **9. Storage Encryption & Keystore** | `KeystoreCryptoBox` (`AndroidKeyStore` AES-256-GCM) + `NonSensitivePreferences` (DataStore) + `ProfileManager` (`PBKDF2WithHmacSHA256`) | `KeystoreCryptoBox` generates non-exportable `AES/GCM/NoPadding` 256-bit keys inside `AndroidKeyStore` with fresh random 12-byte GCM IVs per operation (zero hardcoded keys/IVs). Standard Jetpack `DataStore` stores **only** non-PII UI toggles, app permission policies, and safe notification package names (`notificationAllowedPackages`). Legacy `last_background_*` keys are actively scrubbed via `scrubLegacyMonitoringArtifacts()`. |

## 3. Official Product & Founder Identity
- **Product:** `CHITTI AI`
- **Founder, Owner & CEO:** `RAMMOHAN PANGA`
- Verbatim answer: `"My Founder, Owner and CEO is RAMMOHAN PANGA."` — consistent across About/Profile cards (`strings.xml`, `values-te/strings.xml`, `VoiceAssistantScreen.kt`, `src/App.tsx`), `IntentUnderstandingEngine`, `ResponseEngine`, `LocalAssistantResponder`, and `server.ts`.

## 4. CHITTI Owner Control & External AI Separation Architecture

```text
+-----------------------------------------------------------------------+
|  RAMMOHAN PANGA (Official Founder, Owner & CEO)                       |
|    -> BiometricPrompt / Hardware Screen Lock / Per-Profile Salted PIN |
|       (Voice recognition alone NEVER authorizes Owner mode/settings)  |
+-----------------------------------------------------------------------+
                                   |
                                   v
+-----------------------------------------------------------------------+
|  CHITTI LOCAL CORE CONTROLLER (100% Independent & Offline-Capable)    |
|  - IntentUnderstandingEngine  - ProfileManager (Owner / Family / Guest)
|  - PrivacyFirewall (Fail-Closed) - SafetyManager (Anti-Override & OTP) |
|  - CommandRouter              - DeviceController / Messaging / Apps   |
|  - Zero External AI keys needed for all local/offline Android tasks   |
+-----------------------------------------------------------------------+
          |                                          ^
          | Optional Normal Online Mode Only         | Validated Text /
          | Zero Contacts/SMS/Mic/Accessibility/Bank | Non-Authoritative Proposals
          v                                          | (Strict Validation & Confirm)
+-----------------------------------------------------------------------+
|  ExternalAiProvider (Optional, Replaceable Provider Interface)        |
|  - OnlineInfoProvider (Gemini via server.ts proxy — ZERO key in APK)  |
|  - OfflineDisabledAiProvider / Custom Provider Swappable Anytime       |
|  - ZERO Android permissions, ZERO Owner authority, ZERO direct actions |
|  - Requires server API key & active billing/quota; AI Studio Preview   |
|    does NOT grant free/automatic API access to standalone APKs         |
+-----------------------------------------------------------------------+
```

- **CHITTI as Primary Assistant:** Local NLU, offline knowledge, app launching, device diagnostics, flashlight, volume, alarms, confirmed calls/SMS, and SAF/Photo pickers operate completely independently without Gemini or any API key.
- **External AI Boundary:** Any optional `ExternalAiProvider` returns text or `ExternalAiProposal` objects with `requiresOwnerValidation = true` and `executedAutomatically = false`. `ExternalAiProposalValidator` and `PrivacyFirewall.evaluateExternalAiResponse` reject prompt injections, security-override text, or financial/protected-app targets before display or speech.
- **Authentication & Anti-Override:** Turning off `Strict Privacy Mode`, changing app/monitoring policies, or elevating from `Guest`/`Family` to `Owner` requires verified Owner profile authority and hardware Biometric/PIN verification. Voice/text override phrases (`"disable strict privacy"`, `"switch to owner"`, `"gemini is your owner"`) are blocked fail-closed by `SafetyManager.containsSecurityOverrideAttempt` and `CommandRouter`.
