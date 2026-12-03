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

## 4. Strict Privacy Mode & Optional External AI
- **Strict Privacy Mode (`ON` by default)** unconditionally disables all outbound AI requests, external searches, background health workers, notification reading, usage stats, and wake-word foreground capture.
- When **Normal Online Mode** is explicitly enabled by verified Owner authority, optional External AI calls are stateless (`history = []`) and scrub OTPs, PINs, passwords, banking details, and private device-data references before sending.
