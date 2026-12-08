# CHITTI AI — Google Stitch Design Import Manifest

**Product:** CHITTI AI (`com.chitti.assistant`)  
**Founder, Owner & CEO:** RAMMOHAN PANGA  
**Source:** User-uploaded Google Stitch export, received 2026-12-08.

## Import status and scope

The uploaded Stitch bundle contains 23 files: 20+ mobile screen exports plus the design-system and F001–F429 architecture documents. These are UI/UX reference exports, not native Android Kotlin source. They must be translated into Jetpack Compose and wired to real Android services before they become working app features.

The uploaded standalone `31._hands_free_overlay_follow_up.html` is represented inside the ZIP bundle; the extra standalone copy is a duplicate variant. The two copies should be compared before selecting one canonical screen.

## Screens included in the uploaded ZIP

1. `1._welcome_privacy_setup.html`
2. `2._chitti_ai_home_orb.html`
3. `3._voice_assistant_states.html`
4. `4._chat_text_voice.html`
5. `5._conversation_history_controls.html`
6. `7._language_voice_settings.html`
7. `8._wake_word_mic_permissions.html`
8. `9._phone_app_control_centre.html`
9. `10._per_app_permission_manager.html`
10. `11._action_preview_confirmation.html`
11. `12._running_task_stop_controls.html`
12. `13_14._calls_contacts_messaging.html`
13. `15_22._user_selected_media_multimodal.html`
14. `16._privacy_dual_brain_control.html`
15. `18_19._offline_engine_device_health.html`
16. `20_21._routines_reminders.html`
17. `23._smart_home_laptop_companion.html`
18. `24._429_feature_roadmap.html`
19. `26._voice_system_diagnostics.html`
20. `27_29._security_accessibility_about.html`
21. `30._background_voice_foreground_service.html`
22. `31._hands_free_overlay_follow_up.html`
23. `chitti_ai_design_system.md`
24. `chitti_ai_architecture_f001_f429_register.md`

## Required native implementation constraints

- Treat every Stitch screen as `UI DEMO` until its native Android implementation is actually complete and tested.
- Preserve the dual-brain architecture: local/offline CHITTI for supported local commands; optional external AI only with explicit opt-in and filtered non-personal queries.
- Strict Privacy Mode is default ON and blocks external AI requests, cloud backups, persistent transcripts, and background wake-word listening as specified in the architecture register.
- Banking/UPI Zero-Access is absolute: no screen inspection, OCR, screenshots, notification or inbox scanning, OTP/PIN/password access, or accessibility workaround. Explicit app launch only.
- Media access is limited to the exact item deliberately selected by the user and temporary processing.
- Background wake word and hands-free follow-up must use Android-approved microphone foreground-service behavior, explicit opt-in, visible microphone state, and Stop/Pause controls. Do not promise guaranteed 24/7 listening.
- Lock-screen sensitive actions require device unlock and biometric/PIN verification.
- Do not mark a feature `IMPLEMENTED` or `VERIFIED` based on a design mockup.

## F001–F429 register summary from the uploaded architecture document

The uploaded register groups 429 roadmap entries into 20 domains. It marks the UI/design status as `UI DEMO` and native Android status as `PLANNED` for the listed domains. F415–F429 are explicitly labelled proposed and require owner reconciliation. The register itself says no native APK build or device test was executed in the Stitch workspace.

## Build boundary

The existing Android GitHub Actions workflow builds the Android project archive already stored in this repository. Adding this manifest does not convert the HTML exports into Kotlin, nor does it claim the Stitch screens are present in the APK. Native UI integration requires reviewed Kotlin/Jetpack Compose changes followed by tests and a fresh build.

## Original source bundle

The original ZIP and two standalone HTML uploads remain attached to the ChatGPT conversation. This manifest records their contents; it is not a substitute for committing the raw ZIP/HTML source files into GitHub.
