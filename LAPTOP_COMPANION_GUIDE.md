# CHITTI AI — Laptop & Desktop Companion Guide (Windows, macOS, Linux)

**Official Product:** CHITTI AI  
**Founder, Owner & CEO:** RAMMOHAN PANGA  

## 1. Honest Architecture Boundary
- **No False Native APK Claims:** Android `.apk` binaries (`com.chitti.assistant`) run natively on **Android phones, tablets, and Android Studio emulators**—they do **not** run directly in a desktop browser or natively on Windows/macOS/Linux without an Android runtime.
- **What `laptop-companion/` Provides:** Inside `CHITTI-COMPLETE-ANDROID-PROJECT.zip`, the **`laptop-companion/`** directory is a real, self-contained **React 19 + TypeScript + Tailwind + Express + Node.js** desktop web application that runs locally in Chrome, Edge, Firefox, or Safari on **Windows, macOS, and Linux**.
- **Zero Phone Control:** The Laptop Companion explicitly sets `directPhoneControl: false` in `/api/health`. A laptop browser does **not** remotely dial calls, send SMS, read Android notifications, open Android Accessibility, or access your phone's storage or banking apps.

## 2. Laptop Companion Capabilities
- Interactive 4-tab CHITTI control preview (`CHITTI` voice/text orb using Web Speech API where supported, `Apps` policy simulator, `Monitor` scam checker & user-selected temp file preview, `Privacy` profile/mode governance).
- `server.ts` local Express API enforcing:
  - **Strict Privacy Mode (`ON` by default):** Returns `HTTP 403` on `/api/assistant/chat`.
  - **Owner Control & Anti-Override Guard:** Blocks prompt-injection/ownership override (`HTTP 422`).
  - **Sensitive Credential / Banking / OTP Filter:** Rejects OTPs, UPI PINs, PAN/IFSC/cards/personal data cues (`HTTP 422`).
  - **Official Founder Identity Reply:** Answers Founder/Owner/CEO questions accurately offline with `"My Founder, Owner and CEO is RAMMOHAN PANGA."` (`HTTP 200`).
  - **Optional Gemini Server Proxy:** Uses server-side `process.env.GEMINI_API_KEY` only (never exposed to browser JavaScript), disabled when Strict Privacy is ON.

## 3. Running on Windows, macOS, or Linux
Prerequisites: **Node.js 20+** and `npm`.

```bash
cd laptop-companion
npm install
npm run lint
npm test
npm run build
npm run dev
```

Open **`http://localhost:3000`** in your desktop browser.

### Optional: Enabling Gemini Text Queries on Laptop Companion
1. Copy `.env.example` to `.env` inside `laptop-companion/`.
2. Set `GEMINI_API_KEY=<your-api-key>` inside `.env` (never commit `.env`).
3. Start `npm run dev`, turn **Strict Privacy Mode OFF**, and turn **Online Mode ON** in the Privacy tab.
