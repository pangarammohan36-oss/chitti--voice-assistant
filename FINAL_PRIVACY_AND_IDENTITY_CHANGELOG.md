# CHITTI AI — Final Privacy, Feature Restoration, Security Audit & Founder Identity Changelog

## Summary of Updates

### 1. Restored Mandatory Phone, SMS & AI Capabilities (With User Confirmation)
- **Phone Calls (`CALL_PHONE` + `"Open Dialer"` fallback):** Restored `android.permission.CALL_PHONE` in `AndroidManifest.xml`, `MainActivity.kt` runtime permission launcher, `MessagingDispatcher.placeDirectCall`, and `ConfirmationDialogCard` offering **"Confirm & Call"** (`ACTION_CALL`) plus secondary **"Open Dialer"** (`ACTION_DIAL`).
- **SMS Sending (`SEND_SMS` + `"Messages Draft"` fallback):** Restored `android.permission.SEND_SMS` with recipient/message preview, `ConfirmationDialogCard` offering **"Confirm & Send SMS"** (`SmsManager` + package-scoped `PendingIntent.FLAG_IMMUTABLE`) and secondary **"Messages Draft"** (`ACTION_SENDTO`). Blocked financial/OTP/PIN payloads via `PrivacyFirewall` BEFORE telephony submission.
- **Non-Financial SMS Reading (`READ_SMS` + `SmsPrivacyFilter`):** Created `SmsInboxReader.kt` and wired `ParsedIntent.ReadSmsMessages`. Reads max 5 recent non-financial SMS in volatile RAM ONLY; `SmsPrivacyFilter` strictly drops bank/UPI/OTP/card/transaction alerts fail-closed.
- **External AI Indicator:** Added clear `[External AI Active — Stateless Single-Turn]` vs `[Local Device Engine]` indicator on reply cards in `VoiceAssistantScreen.kt` and `src/App.tsx`.
- **Network Speech Authorization Gate:** Updated `SpeechPrivacyPolicy.kt` (`mayUseNetwork`), `SpeechManager.kt` (`NetworkAuthorizationRequired`), and `AssistantViewModel.kt` so OS network speech recognition never starts until the user explicitly confirms disclosure in the active session.

### 2. Official Founder, Owner & CEO Identity (`RAMMOHAN PANGA`)
- Configured `RAMMOHAN PANGA` (`Founder, Owner & CEO`, Product: `CHITTI AI`) in `strings.xml`, `values-te/strings.xml`, `VoiceAssistantScreen.kt`, `src/App.tsx`, `IntentUnderstandingEngine.kt`, `ResponseEngine.kt`, `LocalAssistantResponder.kt`, `AssistantViewModel.kt`, and `server.ts`.
- Verbatim answer: **`"My Founder, Owner and CEO is RAMMOHAN PANGA."`**

### 3. Strong Privacy & Anti-Hacking Security Audit
- **Banking, UPI, OTPs & Bank SMS:** Fail-closed blocking across Accessibility, Notification listener allowlist, `SmsPrivacyFilter`, `PrivacyFirewall`, `SafetyManager`, logs, DataStore, and External AI (`server.ts`).
- **Android Keystore Cipher:** Created `KeystoreCryptoBox.kt` (`AndroidKeyStore`, `AES/GCM/NoPadding`, 256-bit key, random 12-byte GCM IV per seal, zero hardcoded secrets).
- **Network & Component Hardening:** `usesCleartextTraffic="false"`, `network_security_config.xml`, `OnlineInfoProvider.validateHttpsEndpoint`, `allowBackup="false"`, `FLAG_IMMUTABLE` scoped intents, and `bun audit` clean (`0 vulnerabilities found` across 261 npm packages).

### 4. Declared Android Manifest Permissions (Least-Privilege Just-in-Time)
- `RECORD_AUDIO`, `ACCESS_NETWORK_STATE`, `INTERNET`, `READ_CONTACTS`, `CALL_PHONE`, `SEND_SMS`, `READ_SMS`
- `FOREGROUND_SERVICE`, `FOREGROUND_SERVICE_MICROPHONE`, `POST_NOTIFICATIONS`, `RECEIVE_BOOT_COMPLETED`, `REQUEST_DELETE_PACKAGES`
- Opt-in special access: `PACKAGE_USAGE_STATS`, `WRITE_SETTINGS`, `BIND_ACCESSIBILITY_SERVICE`, `BIND_NOTIFICATION_LISTENER_SERVICE`
- **Still Omitted:** `READ_MEDIA_IMAGES`, `READ_MEDIA_VIDEO`, `READ_EXTERNAL_STORAGE`, `WRITE_EXTERNAL_STORAGE`, `QUERY_ALL_PACKAGES`, `ACCESS_FINE_LOCATION`, `READ_CALL_LOG`.
