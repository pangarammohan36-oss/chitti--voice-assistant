# CHITTI AI — Privacy Policy & Non-Negotiable Data Protection Rules

**Product:** CHITTI AI (`com.chitti.assistant`)  
**Founder, Owner & CEO:** **RAMMOHAN PANGA** (`"My Founder, Owner and CEO is RAMMOHAN PANGA."`)

## 1. Zero Permanent Personal Data Storage
CHITTI does **not** write personal user data to databases, log files, cache directories, cloud backups (`android:allowBackup="false"`), or analytics SDKs. Specifically, CHITTI never permanently stores:
- Banking credentials, UPI PINs, ATM PINs, card numbers, IFSC codes, CVVs, passwords, or OTPs
- Bank SMS alerts, transaction histories, balances, or financial notifications
- Call logs, contacts lists, SMS messages, WhatsApp chats, emails, photos, videos, PDFs, or screenshots
- Voice audio recordings or conversation transcripts

Non-sensitive Jetpack `DataStore` (`NonSensitivePreferences.kt`) stores **only** UI mode toggles, per-app Allow/Ask/Block rules, and safe non-financial notification package names.

## 2. Fail-Closed Banking & UPI Protection
- CHITTI may open a banking or UPI app **only** when explicitly requested by the user via launcher intent.
- Inside banking, UPI, wallet, brokerage, password-manager, authenticator, or unidentified screens, `ChittiAccessibilityService` evaluates **fail-closed package-level safety via `PrivacyFirewall` before scanning any Accessibility tree node (`0` node traversal)** and blocks inspecting, reading, capturing, OCRing, tapping, scrolling, or typing.
- `SmsInboxReader` (`SmsPrivacyFilter`) and `ChittiNotificationListenerService` (`NotificationPrivacyFilter`) drop bank/UPI/OTP/financial alerts before returning any data to UI, TTS, or RAM context.

## 3. Photo, Video & Document Privacy (User Pickers Only)
- Broad storage permissions (`READ_MEDIA_IMAGES`, `READ_MEDIA_VIDEO`, `READ_EXTERNAL_STORAGE`, `MANAGE_EXTERNAL_STORAGE`) are **NOT** requested.
- Media/document access uses Android's official **Photo Picker (`PickVisualMedia`)** and **Storage Access Framework (`OpenDocument`)** strictly on explicit user command/tap, rejects executables (`.apk`/`.exe`), keeps a single temporary RAM reference cleared on Stop/Clear/Profile Switch/Background, and never uploads selected media or documents to External AI.

## 4. Strict Privacy Mode & External AI Boundary
- **Strict Privacy Mode (`ON` by default)** unconditionally disables all outbound AI requests.
- Normal Online Mode is not consent: each individual text request must carry a fresh explicit user approval before any external AI call. Missing approval fails closed.
- The chat endpoint is text-only and rejects photo/video payloads. The selected-photo/video-to-AI feature is NOT implemented; selected media remains local and is never uploaded by this endpoint.
- Protected personal data (banking/UPI, OTPs, PINs, passwords, private messages, contacts, notifications, device screens, and unselected media) must never be included in external AI requests. Pattern filters are defense-in-depth, not proof that arbitrary text is safe; the client must enforce data-origin restrictions before sending.
