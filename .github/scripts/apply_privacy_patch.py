#!/usr/bin/env python3
"""Apply and verify CHITTI's immutable Strict Privacy + local wake-word patch."""
from pathlib import Path
import base64, gzip, subprocess, sys
root = Path(sys.argv[1]).resolve()
PATCH_GZIP_B64 = """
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
+v+wj/wv9hVtV39SAAA=
"""
patch_bytes = gzip.decompress(base64.b64decode(PATCH_GZIP_B64))
subprocess.run(["patch", "--batch", "--forward", "-p0"], cwd=root, input=patch_bytes, check=True)
def read(rel): return (root / rel).read_text(encoding="utf-8")
prefs = read("app/src/main/java/com/chitti/assistant/core/privacy/NonSensitivePreferences.kt")
vm = read("app/src/main/java/com/chitti/assistant/ui/AssistantViewModel.kt")
ui = read("app/src/main/java/com/chitti/assistant/ui/screens/VoiceAssistantScreen.kt")
wake = read("app/src/main/java/com/chitti/assistant/voice/WakeWordForegroundService.kt")
speech = read("app/src/main/java/com/chitti/assistant/voice/SpeechPrivacyPolicy.kt")
tests = read("app/src/test/java/com/chitti/assistant/voice/SpeechPrivacyPolicyTest.kt")
checks = {
 "Strict Privacy is hardcoded ON": "val strict = true" in prefs,
 "Strict Privacy setter can only persist true": "it[Keys.STRICT_PRIVACY] = true" in prefs and "it[Keys.STRICT_PRIVACY] = enabled" not in prefs,
 "Preference wipe preserves Strict Privacy": "it.clear(); it[Keys.STRICT_PRIVACY] = true" in prefs,
 "No Strict Privacy OFF switch is rendered": "Switch(checked = uiState.strictPrivacyMode" not in ui,
 "UI clearly shows locked ON": ui.count("ALWAYS ON · LOCKED") >= 2,
 "Wake-word preference is not gated by Strict Privacy": "wakeWordEnabled = prefs.wakeWordEnabled," in vm,
 "Strict Privacy collector does not stop wake-word": "if (strict) {\n                    runCatching { appContext.stopService" not in vm,
 "Wake-word uses dedicated on-device recognizer": "SpeechRecognizer.createOnDeviceSpeechRecognizer(this)" in wake,
 "Wake-word has no standard recognizer fallback": "SpeechRecognizer.createSpeechRecognizer(this)" not in wake,
 "Speech policy blocks unsupported on-device recognition": "On-device speech recognition is unavailable. Strict Privacy Mode will not use network speech." in speech,
 "Speech policy blocks unsupported offline locales": "Strict Privacy Mode will not send audio online." in speech,
 "Legacy Android blocks speech rather than use OS network path": "if (strictPrivacyMode) {" in speech and "This Android version cannot guarantee on-device speech." in speech,
 "Unit tests cover strict-mode fallback blocks": tests.count("is SpeechRouteDecision.Blocked") >= 4,
}
for label, ok in checks.items(): print(("PASS" if ok else "FAIL") + ": " + label)
if not all(checks.values()): raise SystemExit("Strict Privacy invariant verification failed; refusing to build APK.")
print("All CHITTI privacy/wake-word invariants verified.")
