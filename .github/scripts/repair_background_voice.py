#!/usr/bin/env python3
from pathlib import Path
import sys

root = Path(sys.argv[1]).resolve()
p = root / "app/src/main/java/com/chitti/assistant/voice/WakeWordForegroundService.kt"
s = p.read_text(encoding="utf-8")

def rep(old, new):
    global s
    count = s.count(old)
    if count != 1:
        raise SystemExit(f"WakeWordForegroundService.kt: expected one anchor, found {count}")
    s = s.replace(old, new, 1)

rep(
'''import com.chitti.assistant.core.model.WakeWordStatus
''',
'''import com.chitti.assistant.core.model.WakeWordStatus
import com.chitti.assistant.core.model.VoicePersona
'''
)
rep(
'''    private var awaitingCommand = false
''',
'''    private var awaitingCommand = false
    private var conversationActive = false
    private var speakResponses = true
    private var speechRate = 1.0f
    private var speechPitch = 1.0f
    private var voicePersona = VoicePersona.CLASSIC
    private var ttsManagerCreated = false
    private val ttsManager by lazy { TTSManager(applicationContext).also { ttsManagerCreated = true } }
    private val conversationTimeout = Runnable {
        conversationActive = false
        awaitingCommand = false
        SafeLogger.d("WakeWordService", "VOICE_CONVERSATION_IDLE_TIMEOUT")
    }
'''
)
rep(
'''            activeLocaleTag = settings.selectedLanguageTag
            mainHandler.post {
''',
'''            activeLocaleTag = settings.selectedLanguageTag
            speakResponses = settings.speakResponsesEnabled
            speechRate = settings.ttsRate
            speechPitch = settings.ttsPitch
            voicePersona = VoicePersona.fromKey(settings.voicePersonaKey)
            mainHandler.post {
'''
)
rep(
'''                    if (awaitingCommand) {
                        awaitingCommand = false
                        if (text.isNotBlank() && !matchesWakePhrase(text)) dispatchRecognizedCommand(text)
                    } else {
                        val afterWake = extractCommandAfterWakePhrase(text)
                        if (afterWake != null) {
                            SafeLogger.d("WakeWordService", "WAKE_PHRASE_DETECTED")
                            if (afterWake.isNotBlank()) dispatchRecognizedCommand(afterWake) else awaitingCommand = true
                        }
                    }
                    if (running) mainHandler.postDelayed({ startCycle() }, if (awaitingCommand) 350L else 3000L)
''',
'''                    if (awaitingCommand || conversationActive) {
                        awaitingCommand = false
                        if (text.isNotBlank() && !matchesWakePhrase(text)) dispatchRecognizedCommand(text)
                    } else {
                        val afterWake = extractCommandAfterWakePhrase(text)
                        if (afterWake != null) {
                            SafeLogger.d("WakeWordService", "WAKE_PHRASE_DETECTED")
                            conversationActive = true
                            mainHandler.removeCallbacks(conversationTimeout)
                            mainHandler.postDelayed(conversationTimeout, 30_000L)
                            if (afterWake.isNotBlank()) dispatchRecognizedCommand(afterWake) else {
                                awaitingCommand = true
                                speakLocal("చెప్పు, వింటున్నాను.")
                            }
                        }
                    }
                    if (running) mainHandler.postDelayed({ startCycle() }, if (conversationActive || awaitingCommand) 4200L else 2500L)
'''
)
rep(
'''    private fun dispatchRecognizedCommand(text: String) {
        val safeCommand = text.trim().take(500)
        if (safeCommand.isBlank()) return
        SafeLogger.d("WakeWordService", "WAKE_COMMAND_CAPTURED")
        if (isAssistantActivityForeground()) {
            sendBroadcast(Intent(ACTION_COMMAND_CAPTURED).setPackage(packageName).putExtra(EXTRA_COMMAND_TEXT, safeCommand))
        } else {
            val shown = FloatingAssistantOverlay.show(this, safeCommand)
            if (!shown) showCommandNotification()
        }
    }
''',
'''    private fun dispatchRecognizedCommand(text: String) {
        val safeCommand = text.trim().take(500)
        if (safeCommand.isBlank()) return
        mainHandler.removeCallbacks(conversationTimeout)
        mainHandler.postDelayed(conversationTimeout, 30_000L)
        SafeLogger.d("WakeWordService", "WAKE_COMMAND_CAPTURED")
        if (isAssistantActivityForeground()) {
            sendBroadcast(Intent(ACTION_COMMAND_CAPTURED).setPackage(packageName).putExtra(EXTRA_COMMAND_TEXT, safeCommand))
        } else {
            if (speakResponses) {
                ttsManager.speak(
                    "నీ మాట విన్నాను. ఈ పనిని పూర్తి చేయడానికి CHITTIని తెరవాలి.",
                    activeLocaleTag, speechRate, speechPitch, voicePersona
                )
            }
            val shown = FloatingAssistantOverlay.show(this, safeCommand)
            if (!shown) showCommandNotification()
        }
    }

    private fun speakLocal(text: String) {
        if (speakResponses) ttsManager.speak(text, activeLocaleTag, speechRate, speechPitch, voicePersona)
    }
'''
)
rep(
'''        serviceScope.cancel()
        destroyRecognizer()
''',
'''        serviceScope.cancel()
        destroyRecognizer()
        if (ttsManagerCreated) ttsManager.shutdown()
'''
)
rep(
    'putExtra(RecognizerIntent.EXTRA_LANGUAGE, if (awaitingCommand) activeLocaleTag else "en-IN")',
    'putExtra(RecognizerIntent.EXTRA_LANGUAGE, if (awaitingCommand || conversationActive) activeLocaleTag else "en-IN")'
)
p.write_text(s, encoding="utf-8")
print("Background wake-word acknowledgement, bounded follow-up listening, and spoken background handoff patched.")
print("Phone actions still require the CHITTI UI where Android requires an Activity or confirmation.")
