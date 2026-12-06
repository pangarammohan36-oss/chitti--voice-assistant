# CHITTI AI — Gemini & External AI Separation Guide

**Official Product Owner:** **RAMMOHAN PANGA**  
**Architecture Principle:** CHITTI belongs strictly to **RAMMOHAN PANGA**. Google AI Studio and Gemini are development tools and optional, replaceable intelligence providers — never CHITTI's owner, controller, or Android permission holder.

## 1. Modular Separation (`ExternalAiProvider.kt`)
- `interface ExternalAiProvider` decouples CHITTI's core Android architecture from any specific LLM vendor:
  - **`OnlineInfoProvider.kt`**: Connects over HTTPS (`validateHttpsEndpoint`) to the server-side proxy (`/api/assistant/chat` in `server.ts`) only when **Strict Privacy Mode is OFF**, **Online Mode is ON**, and user explicitly enables AI Talk / Create Content.
  - **`OfflineDisabledAiProvider`**: Proves CHITTI runs full local voice/device commands, NLU, app launching, diagnostics, calls, SMS, and pickers with zero Gemini API keys or internet.
- Swap to any other provider by implementing `ExternalAiProvider` (`AssistantViewModel.setExternalAiProvider`) without altering CHITTI's command router, privacy firewall, or UI.

## 2. Non-Authoritative Output & Zero Device Access
- Gemini / External AI has **zero** access to Android Accessibility, Microphone, Camera, Contacts, SMS, Notifications, or Telephony APIs.
- All External AI replies and proposals pass through **`ExternalAiProposalValidator`**:
  - Forces `requiresOwnerValidation = true` and `executedAutomatically = false`.
  - Passes text through `PrivacyFirewall.evaluateExternalAiResponse` to block prompt-injection overrides, fake owner claims, or credential solicitation.
  - Rejects any proposal targeting `SECURITY_SETTING_CHANGE`, protected banking/UPI packages, financial actions, or unpermitted Guest actions.
