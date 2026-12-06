# CHITTI Feature Catalogue (Baseline 130 Core Register + Link to 429 Matrix)

> **Full 429-Feature Verification Matrix:** See `docs/FEATURE_MATRIX_429.md` (`F001`–`F429`: `130` reconciled baseline entries + `299` `[Proposed — Reconciliation Needed Against Owner's Original 429 Spec]` entries).

**Honest Status Legend:**
- `Planned` — Designed in roadmap, source not yet written.
- `Implemented (Uncompiled)` — Kotlin/Compose source written in workspace; awaiting GitHub Actions Gradle compilation, unit tests, and real-device check.
- `Compiled` / `Tested` / `Real-Device Verified` — **0 Android features** currently hold these statuses until CI and device testing complete.

## Summary Counts (Baseline `F-001` – `F-130`)
- **Total Baseline Catalogued Features:** 130 (`F-001` – `F-130`)
- **Implemented (Uncompiled):** 111
- **Planned:** 19
- **Compiled:** 0 | **Tested:** 0 | **Real-Device Verified:** 0

---

## Module M1: Voice & Glowing Orb UI (`F-001` – `F-014`) — 14 Implemented (Uncompiled), 0 Planned
- `F-001` Tap-to-talk orb control (`P0`, Offline/Online) — **Implemented (Uncompiled)** (`GlowingOrb.kt`, `VoiceAssistantScreen.kt`, `AssistantScreen.kt`)
- `F-002` Glowing orb Idle state (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-003` Glowing orb Listening state driven by live RMS dB (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-004` Glowing orb Processing state animation (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-005` Glowing orb Speaking state animation (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-006` Persistent visible Speech Recognition Status Indicator (`P0`, Offline) — **Implemented (Uncompiled)** (`SpeechStatusIndicator.kt`)
- `F-007` Instant Stop / Cancel button interrupting STT, TTS & RAM state (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-008` Manual text command bar fallback (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-009` Dark & Light Material 3 theme support (`P1`, Offline) — **Implemented (Uncompiled)** (`Theme.kt`)
- `F-010` Telugu & English string resources (`P1`, Offline) — **Implemented (Uncompiled)** (`values/strings.xml`, `values-te/strings.xml`)
- `F-011` Transparent step-by-step live execution tray (`P0`, Offline) — **Implemented (Uncompiled)** (`AssistantViewModel.kt`, `VoiceAssistantScreen.kt`)
- `F-012` Online / Offline / Privacy Mode status header (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-013` Clear error recovery banner (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-014` Quick-action manual tiles (`Scroll Down`, `Scroll Up`, `Clear RAM`) (`P1`, Offline) — **Implemented (Uncompiled)** (`VoiceAssistantScreen.kt`)

## Module M2: Speech Recognition & Multilingual Input (`F-015` – `F-026`) — 8 Implemented (Uncompiled), 4 Planned
- `F-015` Android `SpeechRecognizer` main-thread lifecycle wrapper (`P0`, Hybrid) — **Implemented (Uncompiled)** (`SpeechManager.kt`)
- `F-016` API 31+ `createOnDeviceSpeechRecognizer` strict offline engine (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-017` `isOnDeviceRecognitionAvailable` + API 33+ `checkRecognitionSupport` runtime locale probe (`P0`, Offline) — **Implemented (Uncompiled)** (`SpeechPrivacyPolicy.kt`, `SpeechManager.kt`)
- `F-018` Language selector (`en-IN`, `te-IN`, `en-US`, `hi-IN`, `kn-IN`, `ta-IN`, `ml-IN`) (`P0`, Hybrid) — **Implemented (Uncompiled)** (`AssistantModels.kt`, `VoiceAssistantScreen.kt`)
- `F-019` Speech recognition engine & installed-pack matrix screen (`P1`, Offline) — **Planned**
- `F-020` Confidence score & empty speech threshold check (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-021` Low-confidence clarification prompt (`P0`, Offline) — **Planned**
- `F-022` Partial speech result streaming to ephemeral RAM display (`P1`, Hybrid) — **Implemented (Uncompiled)**
- `F-023` Speech error code mapper (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-024` Automatic retry-loop prevention (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-025` Audio focus management (`P1`, Offline) — **Planned**
- `F-026` Extensible world-language locale registry (`P2`, Service-dependent) — **Planned**

## Module M3: Natural Text-to-Speech (`F-027` – `F-036`) — 9 Implemented (Uncompiled), 1 Planned
- `F-027` Android `TextToSpeech` initialization & readiness guard (`P0`, Offline) — **Implemented (Uncompiled)** (`TTSManager.kt`)
- `F-028` Non-overlapping utterance queue (`QUEUE_FLUSH`) (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-029` Immediate speech cancellation on Stop (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-030` Automatic locale matching (`te-IN` / `en-IN` / `en-US`) (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-031` Graceful fallback when regional TTS voice is missing (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-032` Adjustable speech rate slider (`P1`, Offline) — **Implemented (Uncompiled)** (`VoiceAssistantScreen.kt`, `NonSensitivePreferences.kt`, `TTSManager.kt`)
- `F-033` Adjustable pitch slider (`P1`, Offline) — **Implemented (Uncompiled)**
- `F-034` Girl AI / Boy AI / Classic female & male voice selector (`P1`, Offline) — **Implemented (Uncompiled)** (`AssistantModels.kt`, `TTSManager.kt`, `VoiceAssistantScreen.kt`)
- `F-035` Spoken-response mute/unmute toggle (`P1`, Offline) — **Implemented (Uncompiled)**
- `F-036` TTS voice data install prompt (`P2`, Offline) — **Planned**

## Module M4: Dynamic App Discovery (`F-037` – `F-046`) — 9 Implemented (Uncompiled), 1 Planned
- `F-037` Dynamic launcher query via `PackageManager` across ALL Play Store, user & Android system apps (`P0`, Offline) — **Implemented (Uncompiled)** (`AppDiscoveryManager.kt`)
- `F-038` Multi-entry activity handling, installer-source classification (`PLAY_STORE` / `USER_OTHER` / `ANDROID_SYSTEM`) & Play Store search fallback (`P0`, Offline/Hybrid) — **Implemented (Uncompiled)**
- `F-039` Case-insensitive & fuzzy typo app matching (`P0`, Offline) — **Implemented (Uncompiled)** (`AppMatcher`, `AppMatcherTest.kt`)
- `F-040` Ambiguous app disambiguation dialog & `ASK_CONFIRM` permission prompt (`P0`, Offline) — **Implemented (Uncompiled)** (`ConfirmationDialogCard.kt`)
- `F-041` Disabled / uninstalled app state detection (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-042` Live `ACTION_PACKAGE_ADDED/REMOVED/CHANGED` broadcast watcher (`P1`, Offline) — **Implemented (Uncompiled)**
- `F-043` Browseable installed apps list, category filters & search filter (`P1`, Offline) — **Implemented (Uncompiled)** (`AppsDiscoveryTab`)
- `F-044` 3-tier per-app (`Allow` / `Ask First` / `Block`) + master system-app & confirm-all permissions (`P1`, Offline) — **Implemented (Uncompiled)** (`NonSensitivePreferences.kt`, `SafetyManager.kt`)
- `F-045` Recent / favorite app quick pins (`P2`, Offline) — **Planned**
- `F-046` Protected banking/UPI & user-blocked Accessibility exclusion (`P0`, Offline) — **Implemented (Uncompiled)** (`SafetyManager.isProtectedPackage`, `isUserBlocked`)

## Module M5: Modular NLU & Ephemeral Context (`F-047` – `F-060`) — 12 Implemented (Uncompiled), 2 Planned
- `F-047` Modular `IntentSchema` registry (`P0`, Offline) — **Implemented (Uncompiled)** (`IntentUnderstandingEngine.kt`)
- `F-048` English + Telugu-English + Hindi-English code-switch parser (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-049` Pronoun & follow-up context (`"adi open chey"`, `"call him"`) per isolated profile (`P0`, Offline) — **Implemented (Uncompiled)** (`ConversationContext`, `ProfileManager.kt`)
- `F-050` Draft last-line edit correction (`UpdateDraftMessage`) (`P1`, Offline) — **Implemented (Uncompiled)**
- `F-051` Multi-step workflow execution steps trace (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-052` Ephemeral RAM transcript/reply state (`P0`, Offline) — **Implemented (Uncompiled)** (`AssistantViewModel.kt`)
- `F-053` Wake-word prefix stripping (`"Hey Chitti ..."`) (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-054` Bilingual reply routing (`te-IN` / `en-IN`) (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-055` Immediate RAM wipe on Stop / Privacy change / Profile switch / Clear (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-056` Spoken ambiguity & unknown command recovery prompt (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-057` Compound 2-step safe command chaining (`"turn on flashlight and check battery"`) (`P2`, Offline) — **Implemented (Uncompiled)** (`IntentUnderstandingEngine.kt`, `CommandRouter.kt`, `AssistantViewModel.kt`)
- `F-058` "Stop" / "Cancel" / "Aapu" interrupt parser (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-059` Custom user voice shortcuts / macros (`P2`, Offline) — **Planned**
- `F-060` Scheduled / deferred routine triggers (`P2`, Offline) — **Planned**

## Module M6: Safety, Confirmation & Scam Shield (`F-061` – `F-074`) — 11 Implemented (Uncompiled), 3 Planned
- `F-061` LOW / MEDIUM / HIGH risk classification (`P0`, Offline) — **Implemented (Uncompiled)** (`SafetyManager.kt`)
- `F-062` Explicit confirmation card for high-risk actions (`P0`, Offline) — **Implemented (Uncompiled)** (`ConfirmationDialogCard.kt`)
- `F-063` Strict Privacy separate external handoff confirmation (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-064` OTP / PIN / password / financial credential auto-send blocker (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-065` Duplicate `actionId` idempotency guard (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-066` `BiometricPrompt` / device-credential gate on high-risk actions (`P0`, Offline) — **Implemented (Uncompiled)** (`BiometricGate`, `MainActivity.kt`)
- `F-067` Protected banking / UPI / wallet / authenticator / brokerage package blocklist (`P0`, Offline) — **Implemented (Uncompiled)** (`SafetyManager.kt`)
- `F-068` User-initiated URL / SMS phishing heuristic analyzer (`P1`, Offline) — **Implemented (Uncompiled)** (`ScamGuard.kt`)
- `F-069` Permission purpose explainer (`P1`, Offline) — **Implemented (Uncompiled)**
- `F-070` Real-time dangerous-link browser interception (`P2`, Offline) — **Planned**
- `F-071` Automatic background SMS/notification scanner (`P2`, Omitted) — **Planned** *(excluded intentionally to preserve strict zero-inspection privacy)*
- `F-072` Emergency 112 SOS quick-dial confirmation trigger (`P2`, Offline) — **Implemented (Uncompiled)** (`IntentUnderstandingEngine.kt`, `AssistantViewModel.kt`, `SafetyManager.kt`)
- `F-073` Non-PII audit summary export (`P2`, Offline) — **Planned**
- `F-074` Safe non-PII diagnostic event logger (`P0`, Offline) — **Implemented (Uncompiled)** (`SafeLogger.kt`)

## Module M7: Privacy & Profiles (`F-075` – `F-084`) — 8 Implemented (Uncompiled), 2 Planned
- `F-075` Strict Privacy Mode toggle (`P0`, Offline) — **Implemented (Uncompiled)** (`SpeechPrivacyPolicy.kt`, `VoiceAssistantScreen.kt`)
- `F-076` Unencrypted `DataStore` restricted strictly to non-PII UI toggles & blocked packages (`P0`, Offline) — **Implemented (Uncompiled)** (`NonSensitivePreferences.kt`)
- `F-077` Graceful mic permission denial + manual text fallback (`P0`, Offline) — **Implemented (Uncompiled)** (`MainActivity.kt`, `VoiceAssistantScreen.kt`)
- `F-078` One-tap Clear RAM & Wipe All Preferences (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-079` Backup opt-out (`allowBackup="false"` + XML rules) (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-080` Owner / Family / Unknown-Guest RBAC profiles (`P1`, Offline) — **Implemented (Uncompiled)** (`ProfileManager.kt`)
- `F-081` Unknown/Guest sensitive-action block (`P1`, Offline) — **Implemented (Uncompiled)**
- `F-082` Salted `PBKDF2WithHmacSHA256` PIN hashing (`P1`, Offline) — **Implemented (Uncompiled)** (`ProfileManager.kt`)
- `F-083` Custom in-app PIN entry dialog UI fallback (`P1`, Offline) — **Planned**
- `F-084` Per-permission live status matrix (`P2`, Offline) — **Planned**

## Module M8: Calls, Contacts & Transparent Messaging (`F-085` – `F-093`) — 9 Implemented (Uncompiled), 0 Planned
- `F-085` Transient RAM-only `ContactsContract` lookup (`P0`, Offline) — **Implemented (Uncompiled)** (`ContactsBridge.kt`)
- `F-086` Contact disambiguation picker (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-087` Confirmed direct `ACTION_CALL` (`CALL_PHONE`) + `"Open Dialer"` (`ACTION_DIAL`) secondary option (`P0`, Offline) — **Implemented (Uncompiled)** (`MessagingDispatcher.kt`, `MainActivity.kt`)
- `F-088` Graceful Contacts/Call/SMS permission denial recovery (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-089` Non-financial SMS inbox reader (`READ_SMS` + fail-closed `SmsPrivacyFilter` dropping bank/UPI/OTP SMS in RAM) (`P0`, Offline) — **Implemented (Uncompiled)** (`SmsInboxReader.kt`)
- `F-090` Default SMS draft handoff (`ACTION_SENDTO`) secondary option never reported as sent (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-091` WhatsApp draft handoff (`wa.me` + Strict Privacy gate) never reported as sent (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-092` Direct `SmsManager` submission with `PendingIntent.FLAG_IMMUTABLE` (package-scoped) + recipient/message preview + confirmation (`P0`, Offline) — **Implemented (Uncompiled)** (`MessagingDispatcher.kt`, `ConfirmationDialogCard.kt`)
- `F-093` Direct action primary button alongside secondary draft/dialer option in Confirmation Card (`P1`, Offline) — **Implemented (Uncompiled)** (`ConfirmationDialogCard.kt`, `VoiceAssistantScreen.kt`)

## Module M9: Device Control (`F-094` – `F-106`) — 10 Implemented (Uncompiled), 3 Planned
- `F-094` Flashlight toggle via `CameraManager.setTorchMode` (`P0`, Offline) — **Implemented (Uncompiled)** (`DeviceController.kt`)
- `F-095` Open Camera via `INTENT_ACTION_STILL_IMAGE_CAMERA` (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-096` Settings deep-links & Android Q+ Internet/Volume panels (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-097` Media volume raise/lower/mute/unmute (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-098` Set Alarm via `AlarmClock.ACTION_SET_ALARM` (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-099` Set Timer via `AlarmClock.ACTION_SET_TIMER` (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-100` Battery percentage, charging status, temperature & health (`P0`, Offline) — **Implemented (Uncompiled)** (`DeviceDiagnostics.kt`)
- `F-101` Available/total RAM & internal storage (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-102` Read current Date & Time locally (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-103` Accessibility Global Back, Home & Recents navigation (`P0`, Offline) — **Implemented (Uncompiled)** (`ChittiAccessibilityService.kt`)
- `F-104` Do Not Disturb / Ringtone mode toggle (`P2`, Offline) — **Planned**
- `F-105` Screen brightness direct slider (`P2`, Offline) — **Planned**
- `F-106` Media playback play/pause/next dispatch (`P2`, Offline) — **Planned**

## Module M10: Optional Accessibility & Problem Mode (`F-107` – `F-116`) — 8 Implemented (Uncompiled), 2 Planned
- `F-107` Opt-in `ChittiAccessibilityService` with explicit XML config & disclosure (`P0`, Offline) — **Implemented (Uncompiled)** (`ChittiAccessibilityService.kt`, `accessibility_service_config.xml`)
- `F-108` Active-window Scroll Down / Scroll Up (`ACTION_SCROLL_FORWARD/BACKWARD` + gesture fallback) (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-109` Visible text/button tap (`tapVisibleText`) (`P1`, Offline) — **Implemented (Uncompiled)**
- `F-110` Non-password text field input (`typeIntoVisibleField`) (`P1`, Offline) — **Implemented (Uncompiled)**
- `F-111` Strict `isPassword` & protected banking/UPI package skip (`P0`, Offline) — **Implemented (Uncompiled)**
- `F-112` `"Show me the problem"` visible error/permission/crash scanner (`P0`, Offline) — **Implemented (Uncompiled)** (`inspectVisibleProblem`)
- `F-113` Diagnostics tab & manual scroll/scan controls (`P0`, Offline) — **Implemented (Uncompiled)** (`DiagnosticsSecurityTab`)
- `F-114` Visual screen highlight overlay (`P2`, Offline) — **Planned**
- `F-115` `ConnectivityManager` internet & validation check (`P0`, Offline) — **Implemented (Uncompiled)** (`ConnectivityObserver.kt`)
- `F-116` Per-app usage/battery culprit breakdown (`P2`, Offline) — **Planned**

## Module M11: Online Information Mode (`F-117` – `F-122`) — 5 Implemented (Uncompiled), 1 Planned
- `F-117` Real-time `ConnectivityManager` (`NET_CAPABILITY_INTERNET` + `NET_CAPABILITY_VALIDATED`) monitor (`P0`, Offline/Online) — **Implemented (Uncompiled)** (`ConnectivityObserver.kt`)
- `F-118` Strict Privacy & Online Mode guardrails (`P0`, Offline/Online) — **Implemented (Uncompiled)** (`OnlineInfoProvider.kt`)
- `F-119` Browser web search handoff (`ACTION_VIEW` with Strict Privacy confirmation) (`P0`, Hybrid) — **Implemented (Uncompiled)**
- `F-120` YouTube search handoff (`ACTION_VIEW` with Strict Privacy confirmation) (`P0`, Hybrid) — **Implemented (Uncompiled)**
- `F-121` Wikipedia REST summary lookup over HTTPS (Online Mode only) (`P1`, Online) — **Implemented (Uncompiled)**
- `F-122` Open-Meteo local weather lookup (`P2`, Online) — **Planned**

## Module M12: Optional Wake Word & Support (`F-123` – `F-126`) — 4 Implemented (Uncompiled), 0 Planned
- `F-123` Opt-in `"Hey Chitti"` foreground mic service (`FOREGROUND_SERVICE_MICROPHONE`) (`P1`, Offline) — **Implemented (Uncompiled)** (`WakeWordForegroundService.kt`)
- `F-124` API 31+ strict on-device enforcement + persistent Stop notification (`P1`, Offline) — **Implemented (Uncompiled)**
- `F-125` OEM battery-kill & restricted-settings guide (`P1`, Offline) — **Implemented (Uncompiled)** (`KNOWN_LIMITATIONS_AND_OEM_GUIDE.md`)
- `F-126` Tap-to-talk fallback when background listening is unavailable/blocked (`P0`, Offline) — **Implemented (Uncompiled)** (`MainActivity.kt`, `VoiceAssistantScreen.kt`)

## Module M13: Privacy-Gated CHITTI AI Talk, Girl/Boy Personas & Content Creation (`F-127` – `F-130`) — 4 Implemented (Uncompiled), 0 Planned
- `F-127` Mode selector (`Device Only`, `AI Talk`, `Create Content`) + Girl AI / Boy AI / Classic voice persona selector (`P0`, Hybrid) — **Implemented (Uncompiled)** (`AssistantModels.kt`, `VoiceAssistantScreen.kt`)
- `F-128` Server-side proxy client (`OnlineInfoProvider.askChittiAi` -> `/api/assistant/chat` backed by `gemini-4-hydrogen`, zero API key in APK) (`P0`, Online) — **Implemented (Uncompiled)** (`OnlineInfoProvider.kt`, `app/build.gradle.kts`, `server.ts`)
- `F-129` Strict Privacy per-prompt confirmation gate + OTP/PIN/banking/ID pre-transmission blocker (`P0`, Offline/Hybrid) — **Implemented (Uncompiled)** (`SafetyManager.kt`, `AssistantViewModel.kt`, `server.ts`)
- `F-130` Ephemeral RAM AI chat history & Content Draft card (Copy / Speak / Clear, wiped on Stop) (`P0`, Offline/Online) — **Implemented (Uncompiled)** (`AssistantViewModel.kt`, `VoiceAssistantScreen.kt`)
