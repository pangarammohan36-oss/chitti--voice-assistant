# Known Android Limitations & Manufacturer (OEM) Guide

## 1. Speech Recognition & Offline Language Packs
- **API 31+ (Android 12+):** CHITTI uses `SpeechRecognizer.createOnDeviceSpeechRecognizer` in Strict Privacy Mode.
- **API 33+ (Android 13+):** CHITTI verifies the requested locale (`en-IN`, `te-IN`, `en-US`, `hi-IN`) via `checkRecognitionSupport` before listening. If the offline pack is missing, Strict Privacy Mode blocks recognition rather than streaming audio online.
- **API 26–30 (Android 8–11):** Dedicated `createOnDeviceSpeechRecognizer` is unavailable. In Strict Privacy Mode while internet is active (`NET_CAPABILITY_VALIDATED`), CHITTI blocks OS `SpeechRecognizer` to prevent silent network audio streaming. Use manual text input or turn off Wi-Fi/Mobile Data for offline voice.
- **Installing Offline Language Packs:** Open Android **Settings -> System (or General Management) -> Languages / On-device recognition / Google Voice Typing -> Offline speech recognition** and download English (India) / Telugu / Hindi if supported by your device's speech engine.

## 2. Package Visibility & App Discovery
- On Android 11+ (API 30+), `<queries>` in `AndroidManifest.xml` grants visibility to launchable apps, `RecognitionService`, and `TTS_SERVICE` without requiring `QUERY_ALL_PACKAGES`.

## 3. Sideloaded APK Restrictions (Android 13+)
- When installing `app-debug.apk` outside Google Play, Android 13+ restricts sensitive permissions such as future `AccessibilityService` opt-in until the user goes to **Settings -> Apps -> CHITTI -> ⋮ (top right) -> Allow restricted settings**.

## 4. Manufacturer (OEM) Background & Battery Limits
- **Xiaomi (MIUI / HyperOS), Realme/Oppo (ColorOS), Vivo (FuntouchOS), Samsung (OneUI):** Aggressively terminate background services and restrict microphone/TTS engines under battery optimization.
- Tap-to-talk while CHITTI is open in the foreground is the guaranteed primary voice interaction mode.

## 5. SMS & Messaging Honesty
- Third-party app intents (`ACTION_SEND`, `ACTION_SENDTO`, WhatsApp handoffs) only open a pre-filled draft; CHITTI never reports them as sent.
- In Strict Privacy Mode, external data-sharing handoffs require separate explicit user confirmation.
- Even when `SmsManager` (`RESULT_OK`) is implemented in a later phase, `RESULT_OK` confirms only telephony submission acceptance—not recipient delivery.
