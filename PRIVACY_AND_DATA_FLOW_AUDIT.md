# CHITTI Privacy & Data-Flow Audit (Current Source Baseline)

## 1. Zero-Persistence & Zero-Transmission Rules
CHITTI NEVER stores or transmits to any database, analytics platform, crash logger, or cloud server:
- Bank account or UPI details, PINs, passwords, OTPs, or authentication codes
- Private messages, SMS contents, contact lists, phone numbers, or call logs
- Photos, videos, PDFs, private documents, emails, or private screen contents
- Microphone audio recordings, conversation transcripts, or notification summaries
- App usage statistics snapshots (live in volatile RAM only while Usage Monitoring is ON)

## 2. Nine-Surface Audit Matrix

| Surface | Current Implemented State | Technical Control Enforced |
| :--- | :--- | :--- |
| **1. Permissions** | `RECORD_AUDIO`, `ACCESS_NETWORK_STATE`, `INTERNET`, `READ_CONTACTS`, `CALL_PHONE`, `SEND_SMS`, `FOREGROUND_SERVICE`, `FOREGROUND_SERVICE_MICROPHONE`, `POST_NOTIFICATIONS`, `REQUEST_DELETE_PACKAGES`, plus opt-in special access (`PACKAGE_USAGE_STATS`, `WRITE_SETTINGS`, `BIND_ACCESSIBILITY_SERVICE`, `BIND_NOTIFICATION_LISTENER_SERVICE`) | Runtime permissions requested just-in-time. Special accesses (`UsageStats`, `WriteSettings`, `Accessibility`, `NotificationListener`) are strictly opt-in, explained via explicit consent/settings screens, and never enabled silently. Optional hardware features marked `required="false"`. |
| **2. Network Requests** | `ConnectivityObserver` (`TRANSPORT_WIFI`, `TRANSPORT_CELLULAR`, `VALIDATED`) + optional `OnlineInfoProvider` | `ConnectivityObserver` inspects `ConnectivityManager`. Background Wikipedia lookup is **strictly blocked** whenever `strictPrivacyMode == true`, `onlineModeEnabled == false`, or offline. Optional CHITTI AI Talk (Classic / Girl AI / Boy AI) & Content Creation calls (`/api/assistant/chat`) are blocked by default in Strict Privacy Mode until per-prompt confirmation, and block OTPs/PINs/passwords/banking terms on both client and server. App Usage & Notification data are NEVER transmitted over network. |
| **3. Speech Services** | `SpeechPrivacyPolicy` + `SpeechManager` + `WakeWordForegroundService` | API 31+ uses `createOnDeviceSpeechRecognizer`; API 33+ verifies locale support via `checkRecognitionSupport`; never falls back silently to network speech in Strict Privacy Mode. |
| **4. Accessibility & Notifications** | Optional `ChittiAccessibilityService` + `AccessibilityOnboardingDialog`; Optional `ChittiNotificationListenerService` + `NotificationPrivacyFilter` | Both OFF by default. Accessibility shows an explicit consent dialog before launching Settings and strictly blocks `isPassword` fields + `SafetyManager.SENSITIVE_PACKAGE_BLOCKLIST` + user-blocked apps. Notification listener filters out banking/UPI/password apps, muted packages, and all OTP/PIN/password/banking keywords; kept in RAM only (max 25 entries) and immediately wiped when toggled OFF. |
| **5. Logs** | `SafeLogger.kt` + `proguard-rules.pro` | `SafeLogger` logs component + event codes only. User speech, transcripts, AI prompts/replies, notifications, usage durations, phone numbers, and contact names are never logged. R8 strips debug logs in release builds. |
| **6. Backups** | `AndroidManifest.xml`, `backup_rules.xml`, `data_extraction_rules.xml` | `android:allowBackup="false"` and explicit `<exclude>` rules block cloud backup and device-to-device transfer. |
| **7. Temporary Memory** | `ConversationContext`, `aiHistory`, `ChittiNotificationListenerService.summaries`, `AssistantUiState` | Contacts, drafts, transcripts, notification summaries, and usage snapshots live in volatile RAM only; cleared on `STOP`, `Cancel`, Strict Privacy toggle, feature toggle OFF, `Clear RAM`, `MainActivity.onStop()`, and `ViewModel.onCleared()`. |
| **8. Third-Party Libraries** | Android APK: AndroidX (`core`, `fragment`, `biometric`, `datastore-preferences`), Compose BOM, Kotlin Coroutines, JUnit; Server Proxy (`server.ts`): `@google/genai` | Zero Firebase, Crashlytics, Analytics, AdMob, or embedded API keys in the Android APK. All AI generation runs server-side in `server.ts`. |
| **9. Storage Encryption** | `NonSensitivePreferences` (DataStore) + `ProfileManager` (`PBKDF2WithHmacSHA256`) | Standard Jetpack `DataStore` stores **only** non-PII UI toggles, app permission policies, and muted notification package names (`usageMonitoringEnabled`, `notificationMonitoringEnabled`, `notificationMutedPackages`, etc.). Destructive/sensitive confirmations (`UNINSTALL_APP`, `CALL`, `MESSAGE_HANDOFF`) use `BiometricPrompt` / salted `PBKDF2WithHmacSHA256`. |
