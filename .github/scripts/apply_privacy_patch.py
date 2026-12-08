#!/usr/bin/env python3
from pathlib import Path
import sys
R=Path(sys.argv[1]).resolve()
def rep(path, old, new, n=1):
 p=R/path; s=p.read_text(encoding='utf-8'); c=s.count(old)
 if c!=n: raise SystemExit(f'{path}: expected {n}, found {c}: {old[:65]!r}')
 p.write_text(s.replace(old,new),encoding='utf-8')
P='app/src/main/java/com/chitti/assistant/core/privacy/NonSensitivePreferences.kt'
rep(P,'val strict = prefs[Keys.STRICT_PRIVACY] ?: true','val strict = true')
rep(P,'val strict = it[Keys.STRICT_PRIVACY] ?: true','val strict = true',3)
rep(P,'''    suspend fun setStrictPrivacyMode(enabled: Boolean) {
        dataStore.edit {
            it[Keys.STRICT_PRIVACY] = enabled
            if (enabled) {
                it[Keys.ONLINE_MODE] = false
                // Preserve the separate local-only wake-word opt-in.
                it[Keys.USAGE_MONITORING] = false
                // Preserve the separate local-only WhatsApp/Instagram notification opt-in.
                it[Keys.BG_HEALTH_MONITORING] = false
            }
        }
    }''','''    suspend fun setStrictPrivacyMode(enabled: Boolean) {
        dataStore.edit {
            it[Keys.STRICT_PRIVACY] = true
            it[Keys.ONLINE_MODE] = false
            it[Keys.USAGE_MONITORING] = false
            it[Keys.BG_HEALTH_MONITORING] = false
        }
    }''')
rep(P,'dataStore.edit { it.clear() }','dataStore.edit { it.clear(); it[Keys.STRICT_PRIVACY] = true }')
V='app/src/main/java/com/chitti/assistant/ui/AssistantViewModel.kt'
rep(V,'                    runCatching { appContext.stopService(Intent(appContext, WakeWordForegroundService::class.java)) }\n','')
rep(V,'wakeWordEnabled = prefs.wakeWordEnabled && !strict,','wakeWordEnabled = prefs.wakeWordEnabled,')
rep(V,'private fun applyStrictPrivacyMode(enabled: Boolean) {','private fun applyStrictPrivacyMode(@Suppress("UNUSED_PARAMETER") requested: Boolean) {\n        val enabled = true')
rep(V,'if (_uiState.value.strictPrivacyMode && enabled) {','if (enabled) {')
U='app/src/main/java/com/chitti/assistant/ui/screens/VoiceAssistantScreen.kt'
rep(U,'Switch(checked = uiState.strictPrivacyMode, onCheckedChange = onToggleStrictPrivacy)','Text("ALWAYS ON · LOCKED", color = MaterialTheme.colorScheme.primary, fontWeight = FontWeight.Bold)',2)
rep(U,'Blocks External AI/network use by default. Only one-session OS speech conversion can be used after your explicit approval; wake-word remains on-device with a visible microphone notification.','Permanently locked ON. No OFF switch or bypass. External AI/network requests are blocked; wake-word uses Android on-device recognition only with a visible microphone notification.')
rep(U,'Requires Strict Privacy Mode OFF and internet. Sends single-turn non-personal prompts only (zero history).','Unavailable while Strict Privacy is permanently ON. No prompts or audio are sent to external services.')
rep(U,'enabled = !uiState.strictPrivacyMode,\n                        onCheckedChange = onToggleOnlineMode','enabled = false,\n                        onCheckedChange = onToggleOnlineMode')
S='app/src/main/java/com/chitti/assistant/voice/SpeechPrivacyPolicy.kt'
rep(S,'''                    return if (anyRecognitionAvailable) {
                        SpeechRouteDecision.UseStandardRecognizer(requestedLocaleTag, false, "On-device speech is unavailable. Network speech requires your one-session approval.")
                    } else {
                        SpeechRouteDecision.Blocked(SpeechBlockReason.ON_DEVICE_UNAVAILABLE_IN_PRIVACY_MODE, "No Android speech recognition service is available. Install or enable a speech recognition service, then try again.")
                    }''','''                    return SpeechRouteDecision.Blocked(
                        SpeechBlockReason.ON_DEVICE_UNAVAILABLE_IN_PRIVACY_MODE,
                        "On-device speech recognition is unavailable. Strict Privacy Mode will not use network speech. Use text input."
                    )''')
rep(S,'''                        return if (anyRecognitionAvailable) {
                            SpeechRouteDecision.UseStandardRecognizer(requestedLocaleTag, false, "Offline speech pack for $requestedLocaleTag is unavailable. Network speech requires your one-session approval.")
                        } else {
                            SpeechRouteDecision.Blocked(SpeechBlockReason.LOCALE_NOT_SUPPORTED_OFFLINE, "Offline speech pack for $requestedLocaleTag is not installed and no Android speech service is available.")
                        }''','''                        return SpeechRouteDecision.Blocked(
                            SpeechBlockReason.LOCALE_NOT_SUPPORTED_OFFLINE,
                            "Offline speech pack for $requestedLocaleTag is unavailable. Strict Privacy Mode will not send audio online. Use text input."
                        )''')
rep(S,'''        if (strictPrivacyMode && !connectivity.isOffline) {
            return SpeechRouteDecision.UseStandardRecognizer(requestedLocaleTag, false, "This Android version cannot guarantee offline speech. Audio may be processed by the OS speech provider; one-session approval is required.")
        }''','''        if (strictPrivacyMode) {
            return SpeechRouteDecision.Blocked(
                SpeechBlockReason.LEGACY_SDK_ONLINE_PRIVACY_GUARD,
                "This Android version cannot guarantee on-device speech. Strict Privacy Mode blocks voice recognition. Use text input."
            )
        }''')
T='app/src/test/java/com/chitti/assistant/voice/SpeechPrivacyPolicyTest.kt'
def testrep(name,old,new):
 p=R/T;s=p.read_text(encoding='utf-8'); a=s.index('fun `'+name+'`() {'); b=s.find('\n    @Test',a); b=len(s) if b<0 else b; block=s[a:b]
 if block.count(old)!=1: raise SystemExit('test block mismatch: '+name)
 p.write_text(s[:a]+block.replace(old,new,1)+s[b:],encoding='utf-8')
old='        assertTrue(decision is SpeechRouteDecision.UseStandardRecognizer)\n        assertTrue((decision as SpeechRouteDecision.UseStandardRecognizer).mayUseNetwork)'
testrep('api 33 strict privacy proposes network speech for missing offline locale behind consent',old,'        assertTrue(decision is SpeechRouteDecision.Blocked)\n        assertEquals(SpeechBlockReason.LOCALE_NOT_SUPPORTED_OFFLINE, (decision as SpeechRouteDecision.Blocked).reason)')
testrep('api 31 strict privacy proposes network speech when on-device unavailable behind consent',old,'        assertTrue(decision is SpeechRouteDecision.Blocked)\n        assertEquals(SpeechBlockReason.ON_DEVICE_UNAVAILABLE_IN_PRIVACY_MODE, (decision as SpeechRouteDecision.Blocked).reason)')
testrep('api 30 strict privacy proposes online OS speech only behind consent',old,'        assertTrue(decision is SpeechRouteDecision.Blocked)\n        assertEquals(SpeechBlockReason.LEGACY_SDK_ONLINE_PRIVACY_GUARD, (decision as SpeechRouteDecision.Blocked).reason)')
old2='        assertTrue(decision is SpeechRouteDecision.UseStandardRecognizer)\n        val route = decision as SpeechRouteDecision.UseStandardRecognizer\n        assertTrue(route.preferOfflineHint)\n        assertFalse(route.mayUseNetwork)'
testrep('api 30 strict privacy allows OS recognizer with offline hint only when offline',old2,'        assertTrue(decision is SpeechRouteDecision.Blocked)\n        assertEquals(SpeechBlockReason.LEGACY_SDK_ONLINE_PRIVACY_GUARD, (decision as SpeechRouteDecision.Blocked).reason)')
prefs=(R/P).read_text(); vm=(R/V).read_text(); ui=(R/U).read_text(); wake=(R/'app/src/main/java/com/chitti/assistant/voice/WakeWordForegroundService.kt').read_text(); speech=(R/S).read_text()
checks=[('privacy immutable','val strict = true' in prefs and 'it[Keys.STRICT_PRIVACY] = enabled' not in prefs),('no privacy OFF UI','Switch(checked = uiState.strictPrivacyMode' not in ui and ui.count('ALWAYS ON · LOCKED')>=2),('wake word not strict-gated','wakeWordEnabled = prefs.wakeWordEnabled,' in vm and 'runCatching { appContext.stopService(Intent(appContext, WakeWordForegroundService::class.java)) }' not in vm),('local wake-word only','SpeechRecognizer.createOnDeviceSpeechRecognizer(this)' in wake and 'SpeechRecognizer.createSpeechRecognizer(this)' not in wake),('speech fallback blocked','Strict Privacy Mode will not use network speech.' in speech and 'Strict Privacy Mode will not send audio online.' in speech)]
for name,ok in checks: print(('PASS' if ok else 'FAIL')+': '+name)
if not all(ok for _,ok in checks): raise SystemExit('Privacy guard failed; no APK build.')
print('All Strict Privacy and local wake-word checks passed.')
