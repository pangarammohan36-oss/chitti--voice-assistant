# CHITTI Phase 2 — Ultra Privacy Hardening Change Log & Report

## 1. Scope & Priority Order
Phase 2 hardens CHITTI strictly in the following priority order:
1. **ULTRA PRIVACY**
2. **USER SAFETY**
3. **RELIABILITY**
4. **AI INTELLIGENCE**
5. **EXTRA FEATURES**

**Phase 3 Boundary (Excluded Pending Separate Approval):**
- Android Keystore-encrypted local-only Birthday & Anniversary reminders (CRUD UI + voice reminders)
- Custom PIN entry modal UI (currently gated behind Biometric/Device Credential fallback)

---

## 2. Files Created & Modified in Phase 2

### New Files Created
- `app/src/main/java/com/chitti/assistant/core/privacy/PrivacyFirewall.kt` — Centralized default-deny Privacy Firewall (`evaluateOutboundText`, `evaluateNetworkRequest`, `evaluateAccessibilityAccess`, `containsProtectedFinancialOrAuthScreenCue`, `evaluateNotification`).
- `app/src/test/java/com/chitti/assistant/core/privacy/PrivacyFirewallAndUltraPrivacyTest.kt` — JUnit suite covering Strict Privacy lockdown, Normal Online Mode stateless gating, CommandRouter PII blocking, and Accessibility fail-closed rules.
- `docs/PHASE2_CHANGELOG_AND_REPORT.md` — Phase 2 change log and audit summary.

### Modified Android Source & Manifest
- `app/src/main/AndroidManifest.xml` — Removed `CALL_PHONE` and `SEND_SMS`.
- `app/src/main/java/com/chitti/assistant/core/safety/SafetyManager.kt` — Fail-closed `isProtectedPackage(pkg)` & `isUserBlocked(pkg)` on null/blank/`"unknown"`; expanded financial/auth package blocklist (33+ apps) and keyword checks; UPI VPA, IFSC, 13–19 card digits, Aadhaar/PAN, Telugu OTP keywords (`ఓటీపీ`, `పిన్`), and `containsPersonalPhoneDataReference()`.
- `app/src/main/java/com/chitti/assistant/core/privacy/NonSensitivePreferences.kt` — Removed `LAST_BG_*` / `LAST_ALERT_NOTIFIED_MS` persistent keys, replaced `NOTIFICATION_MUTED_APPS` with explicit `NOTIFICATION_ALLOWED_APPS`, added `scrubLegacyMonitoringArtifacts()`, and enforced Strict Privacy lockdowns inside DataStore reads/writes.
- `app/src/main/java/com/chitti/assistant/privacy/PrivacyController.kt` — Removed confirmation bypass and routed `allowsExternalAiCall` through `PrivacyFirewall`.
- `app/src/main/java/com/chitti/assistant/core/CommandRouter.kt` — Routed outbound/text intents through `PrivacyFirewall`.
- `app/src/main/java/com/chitti/assistant/core/network/OnlineInfoProvider.kt` — Enforced stateless single-turn AI (`history = []`), removed `onlineAiConfirmed` bypass, and gated all network/search/Wikipedia/AI methods through `PrivacyFirewall`.
- `app/src/main/java/com/chitti/assistant/execution/MessagingDispatcher.kt` — Replaced `placeCallOrOpenDialer` with `ACTION_DIAL`-only `openDialer()`, removed `submitDirectSms` and dynamic `BroadcastReceiver`, added `strictPrivacyMode` & `PrivacyFirewall` guards on WhatsApp/SMS handoffs.
- `app/src/main/java/com/chitti/assistant/accessibility/ChittiAccessibilityService.kt` — Required `userCommanded == true`, enforced `PrivacyFirewall.evaluateAccessibilityAccess`, added `isSensitiveNode()` (password `InputType` + OTP/PIN/CVV/card/IFSC/UPI checks), blocked payment-button taps, and cleared `Bundle` inputs after `ACTION_SET_TEXT`.
- `app/src/main/java/com/chitti/assistant/notifications/ChittiNotificationListenerService.kt` — Replaced mute-list with default-deny explicit `allowedPackages`, enforced `strictPrivacyMode`, dropped hidden/ambiguous senders, suppressed RAM-only `privateContactTokensRam`, capped RAM buffer at 15 entries, and added `clearPrivateContactsRam()`.
- `app/src/main/java/com/chitti/assistant/background/HealthWorker.kt` & `BootRecoveryReceiver.kt` — Scrubbed legacy DataStore monitoring keys, cancelled/skipped monitoring under Strict Privacy Mode, and kept health alert cooldowns in volatile RAM only.
- `app/src/main/java/com/chitti/assistant/voice/WakeWordForegroundService.kt` — Set `START_NOT_STICKY`, stopped service on `strictPrivacyMode || !wakeWordEnabled`, supported `EXTRA_LOCALE_TAG`, tightened wake phrases, and used bounded backoff (`1200ms–5000ms`).
- `app/src/main/java/com/chitti/assistant/core/model/AssistantModels.kt` — Replaced `notificationMutedPackages` with `notificationAllowedPackages` + `privateContactTokensRam` and updated privacy notices.
- `app/src/main/java/com/chitti/assistant/privacy/PermissionManager.kt` — Clarified allowlist-only notification listener label.
- `app/src/main/java/com/chitti/assistant/MainActivity.kt` — Wired allowlist & RAM-only private contact callbacks; changed `onStop()` to `onActivityBackgrounded()` so mic stops & transient PII wipes without cancelling active non-sensitive TTS playback.
- `app/src/main/java/com/chitti/assistant/ui/AssistantViewModel.kt` — Enforced full Strict Privacy lockdown (halting wake-word service, background work, notification listener, usage monitoring, external searches/URLs), removed `aiHistory` accumulation & `onlineAiConfirmed`, added allowlist + RAM private contact management, scrubbed confirmation PII, and implemented `onActivityBackgrounded()`.
- `app/src/main/java/com/chitti/assistant/ui/screens/VoiceAssistantScreen.kt` — Replaced mute UI with explicit Safe App Allowlist + RAM Private Contacts controls; disabled monitor/wake-word switches during Strict Privacy Mode.

### Modified Tests, Server & Companion UI
- `app/src/test/java/com/chitti/assistant/monitoring/AppUsageAndNotificationFilterTest.kt`
- `app/src/test/java/com/chitti/assistant/core/safety/SafetyAndScamGuardTest.kt`
- `server.ts` & `src/App.tsx`
- `docs/PRIVACY_AND_DATA_FLOW_AUDIT.md`, `docs/IMPLEMENTED_RESTRICTED_AND_UNTESTED_REPORT.md`, `docs/TRACEABILITY_MATRIX.md`
- `public/CHITTI-COMPLETE-ANDROID-PROJECT.zip` & `src/chittiZipBase64.ts`

---

## 3. Before & After Android Permissions (`AndroidManifest.xml`)
- **Removed:**
  - `android.permission.CALL_PHONE` — Replaced by confirmation-only `Intent.ACTION_DIAL` (`openDialer()`).
  - `android.permission.SEND_SMS` — Replaced by confirmation-only `Intent.ACTION_SENDTO` / `Intent.ACTION_VIEW` system composer handoff.
- **Retained (Least-Privilege & Gated):**
  - `RECORD_AUDIO`, `FOREGROUND_SERVICE`, `FOREGROUND_SERVICE_MICROPHONE` — Voice recognition & opt-in wake word (blocked by Strict Privacy Mode).
  - `INTERNET`, `ACCESS_NETWORK_STATE` — Blocked unconditionally by Strict Privacy Mode in `PrivacyFirewall`.
  - `READ_CONTACTS` — Just-in-time volatile RAM contact lookup for calls/messages; never persisted or transmitted.
  - `POST_NOTIFICATIONS` — Opt-in foreground/health notifications.
  - `REQUEST_DELETE_PACKAGES` — Launches owner-confirmed system uninstall dialog (`Intent.ACTION_DELETE`).
  - Opt-in Special Access (`PACKAGE_USAGE_STATS`, `WRITE_SETTINGS`, `BIND_ACCESSIBILITY_SERVICE`, `BIND_NOTIFICATION_LISTENER_SERVICE`) — Off by default; disabled under Strict Privacy Mode.
