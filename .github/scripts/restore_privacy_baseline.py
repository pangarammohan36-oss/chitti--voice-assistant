#!/usr/bin/env python3
"""Restore Build #101 Strict Privacy Mode guarantees after the voice repair."""
from pathlib import Path
import sys

root = Path(sys.argv[1])

def patch(rel, old, new, expected=1):
    path = root / rel
    source = path.read_text(encoding="utf-8")
    count = source.count(old)
    if count != expected:
        raise SystemExit(f"{rel}: expected {expected} match(es), found {count}")
    path.write_text(source.replace(old, new, 1), encoding="utf-8")

# Strict Privacy Mode must disable background wake-word listening.
patch(
    "app/src/main/java/com/chitti/assistant/core/privacy/NonSensitivePreferences.kt",
    "wakeWordEnabled = prefs[Keys.WAKE_WORD] ?: false,",
    "wakeWordEnabled = if (strict) false else (prefs[Keys.WAKE_WORD] ?: false),"
)
patch(
    "app/src/main/java/com/chitti/assistant/core/privacy/NonSensitivePreferences.kt",
    """            if (enabled) {
                it[Keys.ONLINE_MODE] = false
                // Preserve the separate local-only wake-word opt-in.
                it[Keys.USAGE_MONITORING] = false""",
    """            if (enabled) {
                it[Keys.ONLINE_MODE] = false
                it[Keys.WAKE_WORD] = false
                it[Keys.USAGE_MONITORING] = false"""
)
patch(
    "app/src/main/java/com/chitti/assistant/core/privacy/NonSensitivePreferences.kt",
    """    suspend fun setWakeWordEnabled(enabled: Boolean) {
        // Controls only the explicitly enabled on-device foreground microphone service.
        dataStore.edit { it[Keys.WAKE_WORD] = enabled }
    }""",
    """    suspend fun setWakeWordEnabled(enabled: Boolean) {
        dataStore.edit {
            val strict = it[Keys.STRICT_PRIVACY] ?: true
            it[Keys.WAKE_WORD] = if (strict) false else enabled
        }
    }"""
)

# Turning Strict Privacy ON immediately stops wake-word service and clears its UI state.
patch(
    "app/src/main/java/com/chitti/assistant/ui/AssistantViewModel.kt",
    """        if (enabled) {
            // Local-only, explicitly opted-in on-device wake-word may continue in Strict Privacy Mode.
            healthScheduler.disableMonitoring()""",
    """        if (enabled) {
            runCatching { appContext.stopService(Intent(appContext, WakeWordForegroundService::class.java)) }
            healthScheduler.disableMonitoring()"""
)
patch(
    "app/src/main/java/com/chitti/assistant/ui/AssistantViewModel.kt",
    "wakeWordEnabled = it.wakeWordEnabled,",
    "wakeWordEnabled = if (enabled) false else it.wakeWordEnabled,"
)
patch(
    "app/src/main/java/com/chitti/assistant/ui/AssistantViewModel.kt",
    """        if (enabled && !requireOwnerSecurityAuthority("Wake-Word Listening")) return
        if (enabled && !_uiState.value.micPermissionGranted) {""",
    """        if (enabled && !requireOwnerSecurityAuthority("Wake-Word Listening")) return
        if (enabled && _uiState.value.strictPrivacyMode) {
            _uiState.update {
                it.copy(errorDetail = "Strict Privacy Mode keeps Wake-Word background listening OFF. Turn OFF Strict Privacy Mode first.")
            }
            return
        }
        if (enabled && !_uiState.value.micPermissionGranted) {"""
)

# Keep the repaired one-utterance command capture, but never run wake-word while Strict Privacy is ON.
patch(
    "app/src/main/java/com/chitti/assistant/voice/WakeWordForegroundService.kt",
    "if (!settings.wakeWordEnabled) {",
    "if (settings.strictPrivacyMode || !settings.wakeWordEnabled) {"
)

# Restore accurate UI and privacy disclosures.
patch(
    "app/src/main/java/com/chitti/assistant/ui/screens/VoiceAssistantScreen.kt",
    "Blocks External AI/network use by default. Only one-session OS speech conversion can be used after your explicit approval; wake-word remains on-device with a visible microphone notification.",
    "Blocks ALL CHITTI external network/AI requests and stops Wake-Word, App Usage, Notification Summaries, and Health Scheduling."
)
patch(
    "app/src/main/java/com/chitti/assistant/ui/screens/VoiceAssistantScreen.kt",
    'WakeWordStatus.Off -> "Off (enable for local-only on-device wake word)"',
    'WakeWordStatus.Off -> if (uiState.strictPrivacyMode) "Disabled in Strict Privacy Mode" else "Off (Tap-to-talk recommended for battery)"'
)
patch(
    "app/src/main/java/com/chitti/assistant/ui/screens/VoiceAssistantScreen.kt",
    '                        Text("Keep CHITTI running in the background (do not force-stop it). Say Hey Chitti, pause, then speak your command. A persistent microphone notification stays visible.", style = MaterialTheme.typography.labelSmall)\n',
    ""
)
patch(
    "app/src/main/java/com/chitti/assistant/ui/screens/VoiceAssistantScreen.kt",
    "enabled = !uiState.strictPrivacyMode,\n                        onCheckedChange = onToggleWakeWord",
    "enabled = !uiState.strictPrivacyMode,\n                        onCheckedChange = onWakeWordToggleChanged"
)
patch(
    "app/src/main/java/com/chitti/assistant/privacy/PrivacyController.kt",
    "Blocks External AI/network use by default. Only one-session OS speech conversion is allowed after explicit approval; wake-word is local-only and visible. Usage and scheduled health monitors remain off.",
    "Blocks all CHITTI external network/AI calls even if tapped, and halts wake-word, usage, notification, and health monitors."
)

# Restore Build #101 speech policy: Strict Privacy never falls back to network/OS speech.
patch(
    "app/src/main/java/com/chitti/assistant/voice/SpeechPrivacyPolicy.kt",
    """                    return if (anyRecognitionAvailable) {
                        SpeechRouteDecision.UseStandardRecognizer(requestedLocaleTag, false, "On-device speech is unavailable. Network speech requires your one-session approval.")
                    } else {
                        SpeechRouteDecision.Blocked(SpeechBlockReason.ON_DEVICE_UNAVAILABLE_IN_PRIVACY_MODE, "No Android speech recognition service is available. Install or enable a speech recognition service, then try again.")
                    }""",
    """                    return SpeechRouteDecision.Blocked(
                        reason = SpeechBlockReason.ON_DEVICE_UNAVAILABLE_IN_PRIVACY_MODE,
                        userMessage = "On-device speech recognition is unavailable on this phone. " +
                            "Strict Privacy Mode refuses to fall back to network speech servers. " +
                            "Use the text box below or disable Strict Privacy Mode."
                    )"""
)
patch(
    "app/src/main/java/com/chitti/assistant/voice/SpeechPrivacyPolicy.kt",
    """                        return if (anyRecognitionAvailable) {
                            SpeechRouteDecision.UseStandardRecognizer(requestedLocaleTag, false, "Offline speech pack for $requestedLocaleTag is unavailable. Network speech requires your one-session approval.")
                        } else {
                            SpeechRouteDecision.Blocked(SpeechBlockReason.LOCALE_NOT_SUPPORTED_OFFLINE, "Offline speech pack for $requestedLocaleTag is not installed and no Android speech service is available.")
                        }""",
    """                        return SpeechRouteDecision.Blocked(
                            reason = SpeechBlockReason.LOCALE_NOT_SUPPORTED_OFFLINE,
                            userMessage = "Offline speech pack for $requestedLocaleTag is not installed " +
                                "(available offline: $availablePreview). Strict Privacy Mode will not " +
                                "stream audio online. Download the offline voice pack or switch language."
                        )"""
)
patch(
    "app/src/main/java/com/chitti/assistant/voice/SpeechPrivacyPolicy.kt",
    """        if (strictPrivacyMode && !connectivity.isOffline) {
            return SpeechRouteDecision.UseStandardRecognizer(requestedLocaleTag, false, "This Android version cannot guarantee offline speech. Audio may be processed by the OS speech provider; one-session approval is required.")
        }""",
    """        if (strictPrivacyMode && !connectivity.isOffline) {
            return SpeechRouteDecision.Blocked(
                reason = SpeechBlockReason.LEGACY_SDK_ONLINE_PRIVACY_GUARD,
                userMessage = "Android ${sdkToVersionLabel(sdkInt)} cannot guarantee OS speech services " +
                    "stay offline while internet is active. Turn off Wi-Fi/Mobile Data for offline voice, " +
                    "use the text box below, or disable Strict Privacy Mode."
            )
        }"""
)

# If Android's offline-locale support probe fails, Strict Privacy must block, not use standard speech.
patch(
    "app/src/main/java/com/chitti/assistant/voice/SpeechManager.kt",
    """                    val fallbackDecision = SpeechPrivacyPolicy.evaluate(
                        sdkInt = Build.VERSION.SDK_INT,
                        strictPrivacyMode = strictPrivacyMode,
                        anyRecognitionAvailable = anyAvailable,
                        onDeviceServiceAvailable = false,
                        requestedLocaleTag = localeTag,
                        runtimeSupportedOnDeviceLocales = emptyList(),
                        connectivity = connectivity
                    )
                    executeDecision(token, fallbackDecision, allowNetworkSpeech, onEvent)""",
    """                    if (strictPrivacyMode) {
                        onEvent(
                            SpeechEvent.RouteResolved(
                                SpeechRouteDecision.Blocked(
                                    reason = SpeechBlockReason.LOCALE_NOT_SUPPORTED_OFFLINE,
                                    userMessage = "Could not verify offline language pack for $localeTag " +
                                        "(code $error). Strict Privacy Mode will not fall back to network speech."
                                )
                            )
                        )
                    } else {
                        val fallbackDecision = SpeechPrivacyPolicy.evaluate(
                            sdkInt = Build.VERSION.SDK_INT,
                            strictPrivacyMode = false,
                            anyRecognitionAvailable = anyAvailable,
                            onDeviceServiceAvailable = false,
                            requestedLocaleTag = localeTag,
                            runtimeSupportedOnDeviceLocales = emptyList(),
                            connectivity = connectivity
                        )
                        executeDecision(token, fallbackDecision, allowNetworkSpeech, onEvent)
                    }"""
)

# Update speech policy tests so every online fallback in Strict Privacy is required to block.
patch(
    "app/src/test/java/com/chitti/assistant/voice/SpeechPrivacyPolicyTest.kt",
    """    fun `api 33 strict privacy proposes network speech for missing offline locale behind consent`() {""",
    """    fun `api 33 strict privacy blocks network speech when offline locale is missing`() {"""
)
patch(
    "app/src/test/java/com/chitti/assistant/voice/SpeechPrivacyPolicyTest.kt",
    """        assertTrue(decision is SpeechRouteDecision.UseStandardRecognizer)
        assertTrue((decision as SpeechRouteDecision.UseStandardRecognizer).mayUseNetwork)
    }

    @Test
    fun `strict privacy blocks when no speech recognition provider exists`() {""",
    """        assertTrue(decision is SpeechRouteDecision.Blocked)
        assertEquals(SpeechBlockReason.LOCALE_NOT_SUPPORTED_OFFLINE, (decision as SpeechRouteDecision.Blocked).reason)
    }

    @Test
    fun `strict privacy blocks when no speech recognition provider exists`() {""",
    1
)
patch(
    "app/src/test/java/com/chitti/assistant/voice/SpeechPrivacyPolicyTest.kt",
    """    fun `api 31 strict privacy proposes network speech when on-device unavailable behind consent`() {""",
    """    fun `api 31 strict privacy blocks when on-device recognition is unavailable`() {"""
)
patch(
    "app/src/test/java/com/chitti/assistant/voice/SpeechPrivacyPolicyTest.kt",
    """        assertTrue(decision is SpeechRouteDecision.UseStandardRecognizer)
        assertTrue((decision as SpeechRouteDecision.UseStandardRecognizer).mayUseNetwork)
    }

    @Test
    fun `api 30 strict privacy proposes online OS speech only behind consent`() {""",
    """        assertTrue(decision is SpeechRouteDecision.Blocked)
        assertEquals(SpeechBlockReason.ON_DEVICE_UNAVAILABLE_IN_PRIVACY_MODE, (decision as SpeechRouteDecision.Blocked).reason)
    }

    @Test
    fun `api 30 strict privacy blocks online OS speech`() {"""
)
patch(
    "app/src/test/java/com/chitti/assistant/voice/SpeechPrivacyPolicyTest.kt",
    """        assertTrue(decision is SpeechRouteDecision.UseStandardRecognizer)
        assertTrue((decision as SpeechRouteDecision.UseStandardRecognizer).mayUseNetwork)
    }

    @Test
    fun `api 30 strict privacy allows OS recognizer with offline hint only when offline`() {""",
    """        assertTrue(decision is SpeechRouteDecision.Blocked)
        assertEquals(SpeechBlockReason.LEGACY_SDK_ONLINE_PRIVACY_GUARD, (decision as SpeechRouteDecision.Blocked).reason)
    }

    @Test
    fun `api 30 strict privacy allows OS recognizer with offline hint only when offline`() {"""
)

# CI-level fail-closed assertions prevent accidental reintroduction.
prefs = (root / "app/src/main/java/com/chitti/assistant/core/privacy/NonSensitivePreferences.kt").read_text(encoding="utf-8")
speech = (root / "app/src/main/java/com/chitti/assistant/voice/SpeechPrivacyPolicy.kt").read_text(encoding="utf-8")
wake = (root / "app/src/main/java/com/chitti/assistant/voice/WakeWordForegroundService.kt").read_text(encoding="utf-8")
tests = (root / "app/src/test/java/com/chitti/assistant/voice/SpeechPrivacyPolicyTest.kt").read_text(encoding="utf-8")
if "wakeWordEnabled = if (strict) false" not in prefs or "it[Keys.WAKE_WORD] = false" not in prefs:
    raise SystemExit("Privacy regression: Strict Privacy must force wake-word OFF.")
if "if (settings.strictPrivacyMode || !settings.wakeWordEnabled)" not in wake:
    raise SystemExit("Privacy regression: wake-word service must fail closed in Strict Privacy.")
if "strictPrivacyMode && !connectivity.isOffline" not in speech or "LEGACY_SDK_ONLINE_PRIVACY_GUARD" not in speech:
    raise SystemExit("Privacy regression: online speech must be blocked in Strict Privacy on legacy Android.")
if tests.count("is SpeechRouteDecision.Blocked") < 4:
    raise SystemExit("Privacy regression: strict speech blocking tests are missing.")
print("Build #101 Strict Privacy Mode restored; repaired wake-word command path retained for non-strict mode.")
