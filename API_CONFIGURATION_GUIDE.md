# CHITTI AI — API Keys, Quota, Billing & Standalone APK Guide

## 1. Zero API Keys Required for Local CHITTI Functions
All local and offline capabilities — NLU, English/Telugu responses, glowing orb, on-device speech, TTS voice personas (`Classic`, `Girl AI`, `Boy AI`), dynamic installed app discovery, flashlight, volume, alarms, confirmed calls/SMS, SAF/Photo pickers, banking/UPI firewall, and health diagnostics — run **100% locally with zero API keys, zero quotas, and zero external cost**.

## 2. Where External AI Keys Live (`server.ts` Only)
- **Never store `GEMINI_API_KEY` or cloud secrets inside the Android APK (`app/`).**
- The APK's `BuildConfig.CHITTI_AI_ENDPOINT` points over HTTPS to the backend proxy (`/api/assistant/chat` in `server.ts`), where `process.env.GEMINI_API_KEY` stays strictly server-side.
- Required environment variables (see `.env.example`):
  - `GEMINI_API_KEY` — Configured in **AI Studio Settings -> Secrets** or your own Node/Cloud Run deployment environment.

## 3. Billing, Quotas & Standalone APK Disclosure
- **AI Studio Preview vs Standalone APKs:** Running inside Google AI Studio Preview uses your environment configuration during preview sessions. **Building or installing a standalone Android APK does NOT grant free or automatic Google Gemini API access.**
- **Quotas & Rate Limits:** Optional External AI usage is governed by the Google Cloud / Gemini API project's billing tier and rate limits configured on your server. HTTP `429` (quota exceeded) and `503` (missing key / unavailable) responses are surfaced honestly by `server.ts`, `OnlineInfoProvider.kt`, and `ResponseEngine.kt` without failing local offline controls.
- To run standalone production APKs independently of the preview sandbox URL, deploy `server.ts` (Node/Express) with your own `GEMINI_API_KEY` and set `CHITTI_AI_ENDPOINT` in `app/build.gradle.kts` to your HTTPS backend endpoint before building the APK.
