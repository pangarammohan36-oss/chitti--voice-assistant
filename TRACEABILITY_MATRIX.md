# CHITTI Requirement-to-File-to-Test Traceability Matrix

| Req ID | Prompt Section | Target File(s) | Automated Test File | Current Status |
| :--- | :--- | :--- | :--- | :--- |
| `REQ-01` | 1. Main Vision | `AssistantViewModel.kt`, `VoiceAssistantScreen.kt`, `AssistantScreen.kt` | `IntentUnderstandingEngineTest.kt` | **Implemented (Uncompiled)** |
| `REQ-02` | 2. Dynamic App Discovery | `AndroidManifest.xml` (`<queries>`), `AppDiscoveryManager.kt`, `VoiceAssistantScreen.kt` | `AppMatcherTest.kt` | **Implemented (Uncompiled)** |
| `REQ-03` | 3. NLU & Mixed Language | `IntentUnderstandingEngine.kt`, `LocalAssistantResponder.kt` | `IntentUnderstandingEngineTest.kt`, `LocalAssistantResponderTest.kt` | **Implemented (Uncompiled)** |
| `REQ-04` | 4. Any-App Execution | `ChittiAccessibilityService.kt`, `AccessibilityController`, `AppDiscoveryManager.kt` | `AppMatcherTest.kt`, `IntentUnderstandingEngineTest.kt` | **Implemented (Uncompiled)** |
| `REQ-05` | 5. Transparent Execution | `VoiceAssistantScreen.kt` (Execution Steps), `ConfirmationDialogCard.kt` | `SafetyAndScamGuardTest.kt` | **Implemented (Uncompiled)** |
| `REQ-06` | 6. Calls, Contacts & Messages | `ContactsBridge.kt`, `MessagingDispatcher.kt`, `AssistantViewModel.kt` | `IntentUnderstandingEngineTest.kt` *(Android telephony pending device check)* | **Implemented (Uncompiled)** |
| `REQ-07` | 7. Voice-First & Orb | `GlowingOrb.kt`, `SpeechStatusIndicator.kt`, `VoiceAssistantScreen.kt`, `AssistantScreen.kt` | *(Compose UI / device verification pending CI)* | **Implemented (Uncompiled)** |
| `REQ-08` | 8. Wake Word & Background | `WakeWordForegroundService.kt`, `AndroidManifest.xml`, `MainActivity.kt` | *(Foreground mic test pending real device)* | **Implemented (Uncompiled)** |
| `REQ-09` | 9. Speech & Languages | `SpeechManager.kt`, `SpeechPrivacyPolicy.kt`, `AssistantModels.kt` | `SpeechPrivacyPolicyTest.kt` | **Implemented (Uncompiled)** |
| `REQ-10` | 10. Natural TTS | `TTSManager.kt`, `NonSensitivePreferences.kt`, `VoiceAssistantScreen.kt` | *(Real device TTS verification pending)* | **Implemented (Uncompiled)** |
| `REQ-11` | 11. Online & Offline Modes | `ConnectivityObserver.kt`, `OnlineInfoProvider.kt` | `ConnectivityCapabilityEvaluatorTest.kt` | **Implemented (Uncompiled)** *(Open-Meteo weather Planned)* |
| `REQ-12` | 12. Strict Privacy Rules | `SafeLogger.kt`, `NonSensitivePreferences.kt`, `SpeechPrivacyPolicy.kt`, `backup_rules.xml`, `data_extraction_rules.xml` | `SpeechPrivacyPolicyTest.kt`, `SafetyAndScamGuardTest.kt` | **Implemented (Uncompiled)** |
| `REQ-13` | 13. Owner & Family Profiles | `ProfileManager.kt`, `BiometricGate`, `MainActivity.kt` | `SafetyAndScamGuardTest.kt` | **Implemented (Uncompiled)** |
| `REQ-14` | 14. Device Control | `DeviceController.kt`, `ChittiAccessibilityService.kt`, `DeviceDiagnostics.kt` | `IntentUnderstandingEngineTest.kt` | **Implemented (Uncompiled)** |
| `REQ-15` | 15. Diagnostics & Problem Mode | `DeviceDiagnostics.kt`, `ChittiAccessibilityService.kt` (`inspectVisibleProblem`) | `IntentUnderstandingEngineTest.kt` | **Implemented (Uncompiled)** |
| `REQ-16` | 16. Security & Scam Shield | `ScamGuard.kt`, `SafetyManager.kt` | `SafetyAndScamGuardTest.kt` | **Implemented (Uncompiled)** |
| `REQ-17` | 17. Action Safety & Confirm | `SafetyManager.kt`, `ConfirmationDialogCard.kt`, `AssistantViewModel.kt` | `SafetyAndScamGuardTest.kt` | **Implemented (Uncompiled)** |
| `REQ-18` | 18. Memory & Context | `ConversationContext`, `AssistantViewModel.kt`, `MainActivity.onStop()` | `IntentUnderstandingEngineTest.kt` | **Implemented (Uncompiled)** |
| `REQ-19` | 19. Error Handling | `SpeechManager.kt`, `TTSManager.kt`, `ContactsBridge.kt`, `VoiceAssistantScreen.kt` | `SpeechPrivacyPolicyTest.kt` | **Implemented (Uncompiled)** |
| `REQ-20` | 20. UI & Design | `Theme.kt`, `themes.xml`, `GlowingOrb.kt`, `VoiceAssistantScreen.kt`, `AssistantScreen.kt`, `values-te/strings.xml` | `AssistantScreenUiTest.kt` *(Pending CI & device)* | **Implemented (Uncompiled)** |
| `REQ-21` | 21. Technical Architecture | `build.gradle.kts`, `app/build.gradle.kts`, modular packages | `gradlew lintDebug` *(Pending CI)* | **Implemented (Uncompiled)** |
| `REQ-22` | 22. Permissions & Compliance | `MainActivity.kt`, `AndroidManifest.xml`, `strings.xml`, `ScamGuard.explainPermission` | *(Pending device check)* | **Implemented (Uncompiled)** |
| `REQ-23` | 23. Free Core Cost | `app/build.gradle.kts`, `server.ts` (zero paid SDKs in APK; server-side `gemini-4-hydrogen` + free Wikipedia REST) | Dependency inspection | **Enforced** |
| `REQ-24` | 24. Feature Catalogue | `docs/FEATURE_CATALOGUE.md` | Status audit | **108 Implemented (Uncompiled) / 22 Planned** |
| `REQ-25` | 25. Phased Process | All core modules implemented; 22 optional P1/P2 features deferred | CI & device verification gates | **Source Complete / Awaiting CI & Device** |
| `REQ-26` | 26. Android-Only Workflow | `README.md`, `docs/ANDROID_ONLY_BUILD_AND_INSTALL.md` | Phone-only instructions | **Documented** |
| `REQ-27` | 27. GitHub Actions CI | `.github/workflows/android.yml`, `gradlew`, `gradle/wrapper/gradle-wrapper.jar` | Pending GitHub Actions run | **Workflow Created (Not Yet Run)** |
| `REQ-28` | 28. Traceability Register | `docs/TRACEABILITY_MATRIX.md` | Audit check | **Maintained** |
| `REQ-29` | 29. Device/OEM Reliability | `docs/KNOWN_LIMITATIONS_AND_OEM_GUIDE.md`, `WakeWordForegroundService.kt` | `MainActivity.onStop()` cleanup | **Documented & Guarded** |
| `REQ-30` | 30. CHITTI AI Talk, Girl/Boy Personas & Content Creation | `server.ts`, `OnlineInfoProvider.kt`, `IntentUnderstandingEngine.kt`, `AssistantViewModel.kt`, `VoiceAssistantScreen.kt`, `TTSManager.kt`, `NonSensitivePreferences.kt` | `IntentUnderstandingEngineTest.kt`, `SafetyAndScamGuardTest.kt` | **Web Server Implemented / Android Implemented (Uncompiled)** |
| `REQ-31` | 31. Installed App Icons, Info & Confirmed Uninstall | `AppDiscoveryManager.kt`, `AssistantModels.kt`, `VoiceAssistantScreen.kt`, `AndroidManifest.xml` (`REQUEST_DELETE_PACKAGES`) | `AppMatcherTest.kt`, `IntentUnderstandingEngineTest.kt`, `AppUsageAndNotificationFilterTest.kt` | **Implemented (Uncompiled)** |
| `REQ-32` | 32. Device Thermal, Wi-Fi, Mobile & OS Diagnostics | `DeviceDiagnostics.kt`, `ConnectivityObserver.kt`, `VoiceAssistantScreen.kt` | `ConnectivityCapabilityEvaluatorTest.kt` | **Implemented (Uncompiled)** |
| `REQ-33` | 33. Opt-In App Usage Stats & Notification Filtering | `AppUsageMonitor.kt`, `ChittiNotificationListenerService.kt`, `NonSensitivePreferences.kt`, `VoiceAssistantScreen.kt` | `AppUsageAndNotificationFilterTest.kt`, `IntentUnderstandingEngineTest.kt` | **Implemented (Uncompiled)** |
| `REQ-34` | 34. Accessibility Onboarding, Label Readout, Brightness & Privacy/Location Settings | `AccessibilityOnboardingDialog.kt`, `TransparentExecutionCard.kt`, `DeviceController.kt`, `ChittiAccessibilityService.kt` | `IntentUnderstandingEngineTest.kt` | **Implemented (Uncompiled)** |
