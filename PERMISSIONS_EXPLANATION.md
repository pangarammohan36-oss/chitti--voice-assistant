# CHITTI AI — Android Permissions Explanation (Least-Privilege)

CHITTI (`com.chitti.assistant`) requests permissions **only** when tied to explicit user-requested functionality and keeps **External AI isolated from all Android permissions**.

## 1. Declared Standard & Runtime Permissions (`AndroidManifest.xml`)
| Permission | Request Model | Purpose & Privacy Safeguard |
|---|---|---|
| `RECORD_AUDIO` | Runtime (Just-in-Time) | Powers voice commands and optional on-device speech recognition. Never saved to disk. |
| `INTERNET` & `ACCESS_NETWORK_STATE` | Normal / Install-time | Used strictly for validated connectivity checks and **Normal Online Mode** actions (Wikipedia, browser search, server AI proxy). Unconditionally blocked when **Strict Privacy Mode** (`true` default) is ON. |
| `READ_CONTACTS` | Runtime (Just-in-Time) | Looks up contact names/numbers transiently in volatile RAM strictly when you ask CHITTI to call or message a contact. |
| `CALL_PHONE` | Runtime (Just-in-Time) | Used only after explicit recipient preview + tap (**Confirm & Call**). Falls back to unprivileged Dialer (`ACTION_DIAL`) if denied. |
| `SEND_SMS` | Runtime (Just-in-Time) | Used only after recipient + body preview + explicit tap (**Confirm & Send SMS**); blocks OTP/PIN/banking payloads. Falls back to **Messages Draft** (`ACTION_SENDTO`). |
| `READ_SMS` | Runtime (Just-in-Time) | Reads at most 5 recent SMS in volatile RAM strictly when explicitly requested; `SmsPrivacyFilter` drops bank/UPI/OTP/transaction messages fail-closed before UI/TTS exposure. |
| `FOREGROUND_SERVICE` & `FOREGROUND_SERVICE_MICROPHONE` | Manifest + Runtime Mic | Supports optional user-enabled `"Hey Chitti"` wake-word listener with visible ongoing Stop notification. |
| `POST_NOTIFICATIONS` | Runtime (API 33+) | Displays foreground microphone transparency notification and optional local health alerts. |
| `RECEIVE_BOOT_COMPLETED` | Manifest | Reschedules WorkManager device health checks on reboot **only** if user enabled background health monitoring. |
| `REQUEST_DELETE_PACKAGES` | Manifest | Launches official Android uninstall confirmation dialog (`Intent.ACTION_DELETE`) only when Owner asks to uninstall an app. |

## 2. Opt-In Special Permissions (Disabled by Default)
- `BIND_ACCESSIBILITY_SERVICE` — Optional user-activated control (`Scroll`, `Back`, `Home`, `Recents`, `Tap`). Requires explicit onboarding consent + Restricted Settings unlock on Android 13–16 sideloads; **fail-closed blocked on all banking/UPI/unknown screens**.
- `BIND_NOTIFICATION_LISTENER_SERVICE` — Optional allowlist reader; rejects OTPs, financial alerts, and unapproved packages before RAM storage.
- `PACKAGE_USAGE_STATS` — Optional top-app usage readout in Diagnostics.
- `WRITE_SETTINGS` — Optional screen brightness adjustment.

## 3. Permissions Intentionally OMITTED
- `READ_MEDIA_IMAGES`, `READ_MEDIA_VIDEO`, `READ_MEDIA_AUDIO`, `READ_EXTERNAL_STORAGE`, `WRITE_EXTERNAL_STORAGE`, `MANAGE_EXTERNAL_STORAGE` (uses Android Photo Picker & SAF `OpenDocument` instead)
- `QUERY_ALL_PACKAGES` (uses Play-compliant `<queries>` declarations)
- `READ_CALL_LOG`, `ACCESS_FINE_LOCATION`, `CAMERA` background capture
