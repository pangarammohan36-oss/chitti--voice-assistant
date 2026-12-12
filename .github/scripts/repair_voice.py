#!/usr/bin/env python3
"""Deterministic, integrity-checked CHITTI voice repair payload. Source SHA-256: ff1d5f819bc07e5db54fe0998c119a7e03708ed466f1bcb403a6b285afa89b4d"""
import base64, hashlib, zlib, sys
payload = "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"
source = zlib.decompress(base64.b64decode(payload))
if hashlib.sha256(source).hexdigest() != "ff1d5f819bc07e5db54fe0998c119a7e03708ed466f1bcb403a6b285afa89b4d":
    raise SystemExit("Voice repair payload integrity check failed")
exec(compile(source.decode("utf-8"), __file__ + ".decoded", "exec"), {"__name__": "__main__", "__file__": __file__})



# --- CHITTI runtime reliability repair (runs after the original voice repair) ---
from pathlib import Path as _P
R = _P(sys.argv[1]).resolve()
def _rep(rel, old, new, count=1):
    p = R / rel
    s = p.read_text(encoding="utf-8")
    found = s.count(old)
    if found != count:
        raise SystemExit(f"runtime repair: {rel}: expected {count} matches, found {found}")
    p.write_text(s.replace(old, new, count), encoding="utf-8")

V = "app/src/main/java/com/chitti/assistant/ui/AssistantViewModel.kt"
_rep(V, """        viewModelScope.launch { preferences.setWakeWordEnabled(enabled) }
        if (enabled) {
            val startIntent = Intent(appContext, WakeWordForegroundService::class.java).apply {
                putExtra(WakeWordForegroundService.EXTRA_LOCALE_TAG, _uiState.value.selectedLanguage.bcp47Tag)
            }
            ContextCompat.startForegroundService(appContext, startIntent)
        } else {
            val stopIntent = Intent(appContext, WakeWordForegroundService::class.java).apply {
                action = WakeWordForegroundService.ACTION_STOP_WAKE_WORD
            }
            runCatching { appContext.startService(stopIntent) }
                .onFailure { appContext.stopService(Intent(appContext, WakeWordForegroundService::class.java)) }
        }""", """        viewModelScope.launch {
            // Persist the opt-in before starting the service: otherwise it can read the old
            // false value from DataStore and immediately stop itself.
            preferences.setWakeWordEnabled(enabled)
            if (enabled) {
                ensureWakeWordServiceStarted(_uiState.value.selectedLanguage.bcp47Tag)
            } else {
                wakeServiceRequested = false
                val stopIntent = Intent(appContext, WakeWordForegroundService::class.java).apply {
                    action = WakeWordForegroundService.ACTION_STOP_WAKE_WORD
                }
                runCatching { appContext.startService(stopIntent) }
                    .onFailure { appContext.stopService(Intent(appContext, WakeWordForegroundService::class.java)) }
            }
        }""")
_rep(V, """    fun onWakeWordToggleChanged(
""", """    fun onWakeWordPermissionsDenied(micOk: Boolean, notificationsOk: Boolean) {
        val message = when {
            !micOk -> "Microphone permission is required for on-device wake-word."
            !notificationsOk -> "Allow CHITTI notifications so Android can show the visible microphone-service notification."
            else -> "Wake-word permissions were not granted."
        }
        _uiState.update { it.copy(wakeWordEnabled = false, errorDetail = message, statusHeadline = message) }
        viewModelScope.launch { preferences.setWakeWordEnabled(false) }
        appContext.stopService(Intent(appContext, WakeWordForegroundService::class.java))
    }

    private fun ensureWakeWordServiceStarted(localeTag: String) {
        if (wakeServiceRequested) return
        wakeServiceRequested = true
        val startIntent = Intent(appContext, WakeWordForegroundService::class.java).apply {
            putExtra(WakeWordForegroundService.EXTRA_LOCALE_TAG, localeTag)
        }
        runCatching { ContextCompat.startForegroundService(appContext, startIntent) }
            .onFailure {
                wakeServiceRequested = false
                _uiState.update { state -> state.copy(wakeWordEnabled = false, errorDetail = "Android could not start the background microphone service.") }
                viewModelScope.launch { preferences.setWakeWordEnabled(false) }
            }
    }

    fun onWakeWordToggleChanged(
""")
_rep(V, """    private val speechManager = SpeechManager(application)
""", """    private val speechManager = SpeechManager(application)
    private var wakeServiceRequested = false
""")
_rep(V, """                if (!strict && prefs.usageMonitoringEnabled) {
                    refreshUsageStats()
                }
""", """                if (prefs.wakeWordEnabled && permissionManager.hasMicrophonePermission()) {
                    ensureWakeWordServiceStarted(prefs.selectedLanguageTag)
                } else if (!prefs.wakeWordEnabled) {
                    wakeServiceRequested = false
                }
                if (!strict && prefs.usageMonitoringEnabled) {
                    refreshUsageStats()
                }
""")

# TTS initialization is asynchronous; keep the most recent reply until the engine is ready.
T = "app/src/main/java/com/chitti/assistant/voice/TTSManager.kt"
_rep(T, """    private var currentStatusLabel: String = "Initializing TTS..."
""", """    private var currentStatusLabel: String = "Initializing TTS..."
    private data class PendingSpeech(
        val text: String, val locale: String, val rate: Float, val pitch: Float, val persona: VoicePersona
    )
    private var pendingSpeech: PendingSpeech? = null
""")
_rep(T, """                currentStatusLabel = "TTS Ready"
                _state.value = TtsState.Ready(currentStatusLabel)
""", """                currentStatusLabel = "TTS Ready"
                _state.value = TtsState.Ready(currentStatusLabel)
                pendingSpeech?.let { pending ->
                    pendingSpeech = null
                    speak(pending.text, pending.locale, pending.rate, pending.pitch, pending.persona)
                }
""")
_rep(T, """        val engine = tts
        if (!isInitialized || engine == null || text.isBlank()) return
""", """        if (text.isBlank()) return
        val engine = tts
        if (!isInitialized || engine == null) {
            pendingSpeech = PendingSpeech(text, requestedLocaleTag, speechRate, pitch, persona)
            return
        }
""")
_rep(T, """    fun stop() {
        try {
""", """    fun stop() {
        pendingSpeech = null
        try {
""")

# User-approved overlay permission. No hidden taps or typing are performed in other apps.
M = "app/src/main/AndroidManifest.xml"
_rep(M, """    <uses-permission android:name="android.permission.RECORD_AUDIO" />
""", """    <uses-permission android:name="android.permission.RECORD_AUDIO" />
    <uses-permission android:name="android.permission.SYSTEM_ALERT_WINDOW" />
""")
overlay = """package com.chitti.assistant.voice

import android.content.Context
import android.content.Intent
import android.graphics.PixelFormat
import android.graphics.Typeface
import android.graphics.drawable.GradientDrawable
import android.provider.Settings
import android.view.Gravity
import android.view.View
import android.view.WindowManager
import android.widget.Button
import android.widget.LinearLayout
import android.widget.TextView
import android.util.TypedValue
import com.chitti.assistant.MainActivity

/** User-approved floating wake-command handoff; never interacts with another app's controls. */
object FloatingAssistantOverlay {
    private var manager: WindowManager? = null
    private var panel: View? = null

    fun show(context: Context, command: String): Boolean {
        if (!Settings.canDrawOverlays(context)) return false
        val app = context.applicationContext
        val wm = app.getSystemService(Context.WINDOW_SERVICE) as? WindowManager ?: return false
        remove()
        val root = LinearLayout(app).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(dp(app, 16), dp(app, 12), dp(app, 16), dp(app, 12))
            background = GradientDrawable().apply {
                setColor(0xF01A2030.toInt())
                cornerRadius = dp(app, 18).toFloat()
                setStroke(dp(app, 1), 0xFF56C7E8.toInt())
            }
        }
        root.addView(TextView(app).apply {
            text = "CHITTI heard you"
            setTextColor(0xFFFFFFFF.toInt())
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 16f)
            setTypeface(typeface, Typeface.BOLD)
        })
        root.addView(TextView(app).apply {
            text = command.take(180)
            setTextColor(0xFFE0E8F5.toInt())
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 14f)
            setPadding(0, dp(app, 6), 0, dp(app, 8))
        })
        val actions = LinearLayout(app).apply { orientation = LinearLayout.HORIZONTAL; gravity = Gravity.END }
        actions.addView(Button(app).apply { text = "Close"; setOnClickListener { remove() } })
        actions.addView(Button(app).apply {
            text = "Open CHITTI"
            setOnClickListener {
                val launch = Intent(app, MainActivity::class.java).apply {
                    action = MainActivity.ACTION_HANDLE_WAKE_COMMAND
                    putExtra(MainActivity.EXTRA_WAKE_COMMAND, command.take(500))
                    addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP or Intent.FLAG_ACTIVITY_SINGLE_TOP)
                }
                remove()
                app.startActivity(launch)
            }
        })
        root.addView(actions)
        val params = WindowManager.LayoutParams(
            dp(app, 300), WindowManager.LayoutParams.WRAP_CONTENT,
            WindowManager.LayoutParams.TYPE_APPLICATION_OVERLAY,
            WindowManager.LayoutParams.FLAG_NOT_FOCUSABLE or WindowManager.LayoutParams.FLAG_LAYOUT_IN_SCREEN,
            PixelFormat.TRANSLUCENT
        ).apply {
            gravity = Gravity.TOP or Gravity.END
            x = dp(app, 12)
            y = dp(app, 90)
        }
        return try {
            wm.addView(root, params)
            manager = wm
            panel = root
            true
        } catch (_: Throwable) { false }
    }

    fun remove() {
        val view = panel ?: return
        try { manager?.removeView(view) } catch (_: Throwable) { }
        panel = null
        manager = null
    }

    private fun dp(context: Context, value: Int): Int =
        (value * context.resources.displayMetrics.density).toInt()
}
"""
(R / "app/src/main/java/com/chitti/assistant/voice/FloatingAssistantOverlay.kt").write_text(overlay, encoding="utf-8")

W = "app/src/main/java/com/chitti/assistant/voice/WakeWordForegroundService.kt"
_rep(W, """import android.app.NotificationManager
""", """import android.app.NotificationManager
import android.app.ActivityManager
""")
_rep(W, """        if (intent == null || intent.action == ACTION_STOP_WAKE_WORD) {
""", """        if (intent?.action == ACTION_STOP_WAKE_WORD) {
""")
_rep(W, """        val requestedLocale = intent.getStringExtra(EXTRA_LOCALE_TAG)?.takeIf { it.isNotBlank() }
""", """        val requestedLocale = intent?.getStringExtra(EXTRA_LOCALE_TAG)?.takeIf { it.isNotBlank() }
""")
_rep(W, """        return START_NOT_STICKY
    }

    private fun startCycle() {
""", """        return START_STICKY
    }

    private fun startCycle() {
""")
_rep(W, """        SafeLogger.d("WakeWordService", "WAKE_COMMAND_CAPTURED")
        sendBroadcast(Intent(ACTION_COMMAND_CAPTURED).setPackage(packageName).putExtra(EXTRA_COMMAND_TEXT, safeCommand))
""", """        SafeLogger.d("WakeWordService", "WAKE_COMMAND_CAPTURED")
        if (isAssistantActivityForeground()) {
            sendBroadcast(Intent(ACTION_COMMAND_CAPTURED).setPackage(packageName).putExtra(EXTRA_COMMAND_TEXT, safeCommand))
        } else {
            val shown = FloatingAssistantOverlay.show(this, safeCommand)
            if (!shown) showCommandNotification()
        }
""")
helpers = """
    private fun isAssistantActivityForeground(): Boolean {
        val am = getSystemService(ActivityManager::class.java) ?: return false
        return am.runningAppProcesses.orEmpty().any { process ->
            process.processName == packageName &&
                process.importance == ActivityManager.RunningAppProcessInfo.IMPORTANCE_FOREGROUND
        }
    }

    private fun showCommandNotification() {
        val openIntent = PendingIntent.getActivity(
            this, 4202,
            Intent(this, MainActivity::class.java).apply {
                action = MainActivity.ACTION_HANDLE_WAKE_COMMAND
                addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP or Intent.FLAG_ACTIVITY_SINGLE_TOP)
            },
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
        )
        val notification = NotificationCompat.Builder(this, CHANNEL_ID)
            .setContentTitle("CHITTI heard your command")
            .setContentText("Tap to open CHITTI and continue.")
            .setSmallIcon(android.R.drawable.ic_btn_speak_now)
            .setContentIntent(openIntent)
            .setAutoCancel(true)
            .setPriority(NotificationCompat.PRIORITY_HIGH)
            .build()
        runCatching { getSystemService(NotificationManager::class.java).notify(4202, notification) }
    }
"""
_rep(W, """    private fun stopSelfCleanly() {
""", helpers + """
    private fun stopSelfCleanly() {
""")
_rep(W, """        val phrases = listOf("hey chitti", "hi chitti", "ok chitti", "hello chitti", "హే చిట్టి", "హాయ్ చిట్టి")
""", """        val phrases = listOf("hey chitti", "hey chitty", "hey chiti", "hi chitti", "hi chitty", "ok chitti", "okay chitti", "hello chitti", "హే చిట్టి", "హాయ్ చిట్టి")
""")

A = "app/src/main/java/com/chitti/assistant/MainActivity.kt"
_rep(A, """import android.os.Bundle
""", """import android.os.Bundle
import android.net.Uri
import android.provider.Settings
""")
_rep(A, """class MainActivity : FragmentActivity() {
""", """class MainActivity : FragmentActivity() {
    companion object {
        const val ACTION_HANDLE_WAKE_COMMAND = "com.chitti.assistant.HANDLE_WAKE_COMMAND"
        const val EXTRA_WAKE_COMMAND = "extra_wake_command"
    }
""")
_rep(A, """        }
    }

    override fun onResume() {
""", """        }
        handleWakeCommandIntent(intent)
    }

    override fun onNewIntent(intent: Intent) {
        super.onNewIntent(intent)
        setIntent(intent)
        handleWakeCommandIntent(intent)
    }

    private fun handleWakeCommandIntent(intent: Intent?) {
        if (intent?.action != ACTION_HANDLE_WAKE_COMMAND) return
        val command = intent.getStringExtra(EXTRA_WAKE_COMMAND).orEmpty()
        if (command.isNotBlank()) viewModel.handleWakeWordCommand(command)
    }

    override fun onResume() {
""")
_rep(A, """                    onToggleWakeWord = { enabled ->
""", """                    onRequestOverlayPermission = {
                        if (!Settings.canDrawOverlays(this@MainActivity)) {
                            startActivity(Intent(Settings.ACTION_MANAGE_OVERLAY_PERMISSION, Uri.parse("package:$packageName")))
                        }
                    },
                    onToggleWakeWord = { enabled ->
""")
_rep(A, """                    val micOk = results[Manifest.permission.RECORD_AUDIO] == true ||
                        hasPermission(Manifest.permission.RECORD_AUDIO)
                    if (micOk) {
                        viewModel.onWakeWordToggleChanged(true) {}
                    }
""", """                    val micOk = results[Manifest.permission.RECORD_AUDIO] == true ||
                        hasPermission(Manifest.permission.RECORD_AUDIO)
                    val notificationsOk = Build.VERSION.SDK_INT < Build.VERSION_CODES.TIRAMISU ||
                        results[Manifest.permission.POST_NOTIFICATIONS] == true ||
                        hasPermission(Manifest.permission.POST_NOTIFICATIONS)
                    if (micOk && notificationsOk) {
                        viewModel.onWakeWordToggleChanged(true) {}
                    } else {
                        viewModel.onWakeWordPermissionsDenied(micOk, notificationsOk)
                    }
""")

S = "app/src/main/java/com/chitti/assistant/ui/screens/VoiceAssistantScreen.kt"
_rep(S, """    onTtsParamsChanged: (Float, Float) -> Unit,
    onToggleWakeWord: (Boolean) -> Unit,
""", """    onTtsParamsChanged: (Float, Float) -> Unit,
    onRequestOverlayPermission: () -> Unit,
    onToggleWakeWord: (Boolean) -> Unit,
""")
_rep(S, """                }
            }
        }

        Card(modifier = Modifier.fillMaxWidth()) {
            Column(modifier = Modifier.padding(12.dp)) {
                Text("Voice Assistant & Output""", """                }
                OutlinedButton(onClick = onRequestOverlayPermission, modifier = Modifier.fillMaxWidth()) {
                    Text("Allow CHITTI floating overlay over other apps")
                }
                Text("Grant Display over other apps in Android Settings. When CHITTI hears a wake command in the background, this panel appears; tap Open CHITTI to continue.", style = MaterialTheme.typography.labelSmall)
            }
        }

        Card(modifier = Modifier.fillMaxWidth()) {
            Column(modifier = Modifier.padding(12.dp)) {
                Text("Voice Assistant & Output""")

# Fail the CI build if the key runtime repairs were not applied.
checks = {
    "DataStore write precedes wake service start": "preferences.setWakeWordEnabled(enabled)\n            if (enabled)" in (R / V).read_text(),
    "sticky wake service handles null restart intent": "intent?.action == ACTION_STOP_WAKE_WORD" in (R / W).read_text() and "return START_STICKY" in (R / W).read_text(),
    "TTS queues response until initialized": "pendingSpeech = PendingSpeech" in (R / T).read_text(),
    "overlay permission declared": "android.permission.SYSTEM_ALERT_WINDOW" in (R / M).read_text(),
    "floating overlay class created": (R / "app/src/main/java/com/chitti/assistant/voice/FloatingAssistantOverlay.kt").exists(),
    "background wake command routes to overlay": "FloatingAssistantOverlay.show(this, safeCommand)" in (R / W).read_text(),
    "overlay handoff routes command into MainActivity": "ACTION_HANDLE_WAKE_COMMAND" in (R / A).read_text(),
    "overlay permission UI exists": "onRequestOverlayPermission" in (R / S).read_text(),
    "wake listener requires visible notification permission": "notificationsOk" in (R / A).read_text(),
}
for label, ok in checks.items():
    print(("PASS: " if ok else "FAIL: ") + label)
if not all(checks.values()):
    raise SystemExit("CHITTI runtime repair verification failed; refusing to build.")
print("All CHITTI runtime repair checks passed.")


# Thread the overlay callback through the settings sub-composable (the settings tab is separate).
_rep(S, """    onToggleWakeWord: (Boolean) -> Unit,
    onSelectVoicePersona: (VoicePersona) -> Unit,
""", """    onToggleWakeWord: (Boolean) -> Unit,
    onRequestOverlayPermission: () -> Unit,
    onSelectVoicePersona: (VoicePersona) -> Unit,
""")
_rep(S, """                    onToggleWakeWord = onToggleWakeWord,
                    onSelectVoicePersona = onSelectVoicePersona,
""", """                    onToggleWakeWord = onToggleWakeWord,
                    onRequestOverlayPermission = onRequestOverlayPermission,
                    onSelectVoicePersona = onSelectVoicePersona,
""")
if "onRequestOverlayPermission = onRequestOverlayPermission" not in (R / S).read_text():
    raise SystemExit("Overlay callback was not wired into the Settings tab")
