#!/usr/bin/env python3
from pathlib import Path
import sys,re
R=Path(sys.argv[1]).resolve()
def rep(rel,old,new,n=1):
 p=R/rel;s=p.read_text(encoding="utf-8");c=s.count(old)
 if c!=n: raise SystemExit(f"{rel}: expected {n}, found {c}: {old[:80]!r}")
 p.write_text(s.replace(old,new,n),encoding="utf-8")
F="app/src/main/java/com/chitti/assistant/core/privacy/PrivacyFirewall.kt"
rep(F,"""    /**
     * Strict Privacy Mode completely blocks ALL CHITTI-initiated external network
     * and external cloud/browser requests—even if confirmation was previously requested.
     */
    fun evaluateNetworkRequest(""","""    /**
     * Strict Privacy is a private-data firewall, not an offline switch. Safe internet
     * requests require explicit Online Mode and local screening; no phone context,
     * media, contacts, messages, or conversation history is attached.
     */
    fun evaluateNetworkRequest(""")
rep(F,"""        if (strictPrivacyMode) {
            return FirewallDecision.Deny(
                "Blocked by Strict Privacy Mode: all external network and cloud AI requests are disabled.",
                "STRICT_PRIVACY_LOCKDOWN"
            )
        }
        if (!onlineModeEnabled) {""","""        // Strict Privacy remains ON. Online Mode is separate explicit consent for
        // safe stateless requests; this firewall still screens every outbound payload.
        if (!onlineModeEnabled) {""")
rep(F,"Online Mode is OFF. Enable Online Mode in Privacy settings (with Strict Privacy OFF) for non-personal online tasks.","Online Mode is OFF. Enable it in Privacy settings for safe, non-personal internet requests. Strict Privacy remains ON.")
P="app/src/main/java/com/chitti/assistant/core/privacy/NonSensitivePreferences.kt"
rep(P,"onlineModeEnabled = if (strict) false else (prefs[Keys.ONLINE_MODE] ?: false),","onlineModeEnabled = prefs[Keys.ONLINE_MODE] ?: false,")
rep(P,"""            it[Keys.ONLINE_MODE] = false
            it[Keys.USAGE_MONITORING] = false""","""            // Preserve separate safe-online opt-in; firewall screens every request.
            it[Keys.USAGE_MONITORING] = false""")
rep(P,"""        dataStore.edit {
            val strict = true
            it[Keys.ONLINE_MODE] = if (strict) false else enabled
        }""","""        dataStore.edit { it[Keys.ONLINE_MODE] = enabled }""")
V="app/src/main/java/com/chitti/assistant/ui/AssistantViewModel.kt"
rep(V,"onlineModeEnabled = prefs.onlineModeEnabled && !strict,","onlineModeEnabled = prefs.onlineModeEnabled,")
rep(V,"onlineModeEnabled = if (enabled) false else it.onlineModeEnabled,","onlineModeEnabled = it.onlineModeEnabled,")
rep(V,"""                statusHeadline = if (enabled) {
                    "Strict Privacy Mode ON (External AI/network blocked; opted-in local messaging stays on-device)"
                } else {
                    "Strict Privacy Mode OFF (Owner-verified; Online Mode remains opt-in)"
                }""","""                statusHeadline = "Strict Privacy Mode ON (private data stays local; safe internet needs explicit Online Mode opt-in)" """.rstrip())
rep(V,"""    fun onOnlineModeChanged(enabled: Boolean) {
        if (enabled && !requireOwnerSecurityAuthority("Online Mode")) return
        if (enabled) {
            _uiState.update {
                it.copy(errorDetail = "Strict Privacy Mode blocks all external AI and network requests. Turn OFF Strict Privacy Mode to use Normal Online Mode.")
            }
            return
        }
        viewModelScope.launch { preferences.setOnlineModeEnabled(enabled) }
    }""","""    fun onOnlineModeChanged(enabled: Boolean) {
        if (enabled && !requireOwnerSecurityAuthority("Online Mode")) return
        viewModelScope.launch {
            preferences.setOnlineModeEnabled(enabled)
            _uiState.update {
                it.copy(
                    onlineModeEnabled = enabled,
                    errorDetail = if (enabled) "Online Mode enabled. Safe non-personal requests may use the internet; private phone data remains blocked locally." else null,
                    statusHeadline = if (enabled) "Strict Privacy ON · Safe Online Mode ON" else "Strict Privacy ON · Online Mode OFF"
                )
            }
        }
    }""")
U="app/src/main/java/com/chitti/assistant/ui/screens/VoiceAssistantScreen.kt"
rep(U,"Permanently locked ON. No OFF switch or bypass. External AI/network requests are blocked; wake-word uses Android on-device recognition only with a visible microphone notification.","Permanently locked ON. Private phone data, banking, OTPs, contacts, messages, and personal media stay on-device. Safe general internet requests are separately controlled by Online Mode and screened by the Privacy Firewall. Wake-word stays on-device.")
rep(U,"Unavailable while Strict Privacy is permanently ON. No prompts or audio are sent to external services.","Optional internet access for safe general questions, Wikipedia, and web/YouTube search. Each request is screened locally; no chat history, audio, contacts, messages, banking data, or personal media is attached. The cloud provider receives the approved text query.")
rep(U,"""                        enabled = false,
                        onCheckedChange = onToggleOnlineMode""","""                        enabled = true,
                        onCheckedChange = onToggleOnlineMode""")
rep(U,"Security Policy: Banking, UPI, OTPs, Bank SMS, voice recordings, and unrequested photo/video access are strictly blocked; direct Call/SMS actions require preview + confirmation; Android Keystore AES-256-GCM protects transient keys; Strict Privacy Mode locks external network/AI requests.","Security Policy: Strict Privacy remains ON. Banking, UPI, OTPs, private messages, contacts, voice recordings, and personal media are blocked from cloud transmission. Explicit Online Mode permits only screened, stateless general queries; cloud providers receive the approved query text. Local device actions remain under CHITTI control.")
C="app/src/main/java/com/chitti/assistant/privacy/PrivacyController.kt"
rep(C,"Strict Privacy Mode blocks all external network/AI requests & optional background monitors","Strict Privacy Mode keeps personal data local; safe cloud requests require separate opt-in")
rep(C,'PrivacyGuaranteeItem("Strict Privacy Mode Lockdown", "Blocks External AI/network use by default. Only one-session OS speech conversion is allowed after explicit approval; wake-word is local-only and visible. Usage and scheduled health monitors remain off."),','PrivacyGuaranteeItem("Strict Privacy Firewall", "Always blocks personal phone data, banking/UPI/OTP credentials, private media, and conversation history from cloud transmission. Safe general internet requests require explicit Online Mode opt-in; wake-word remains local-only and visible."),')
rep(C,'PrivacyGuaranteeItem("Zero Conversation History to AI", "Stateless single-turn AI requests in Normal Online Mode only; prior chat turns and phone data are never auto-attached.")','PrivacyGuaranteeItem("Zero Conversation History to AI", "Stateless single-turn AI requests only after explicit Online Mode opt-in; prior chat turns and phone data are never auto-attached.")')
N="app/src/main/java/com/chitti/assistant/core/network/OnlineInfoProvider.kt"
rep(N,'put("strictPrivacyMode", request.strictPrivacyMode)','put("strictPrivacyMode", request.strictPrivacyMode)\n                    put("onlineModeEnabled", request.onlineModeEnabled)')
S="laptop-companion/server.ts"
rep(S,"  strictPrivacyMode?: unknown;\n}","  strictPrivacyMode?: unknown;\n  onlineModeEnabled?: unknown;\n}")
rep(S,"""    const strictPrivacyMode = body.strictPrivacyMode !== false;

    // Rule 5: Strict Privacy Mode unconditionally blocks external AI even if confirmation flags are passed.
    if (strictPrivacyMode) {
      res.status(403).json({
        error:
          'Blocked by Strict Privacy Mode: all external AI requests are disabled until you switch to Normal Online Mode.',
      });
      return;
    }
""","""    // Strict Privacy stays ON as the private-data firewall. Cloud use is a separate
    // explicit opt-in; only screened, stateless text prompts may proceed.
    if (body.onlineModeEnabled !== true) {
      res.status(403).json({
        error: 'Online Mode is OFF. Enable it in CHITTI settings before using cloud AI.',
      });
      return;
    }
""")
T="app/src/test/java/com/chitti/assistant/core/privacy/PrivacyFirewallAndUltraPrivacyTest.kt"
rep(T,"strict privacy mode unconditionally blocks external AI and network requests","strict privacy remains on while explicit safe online requests are allowed")
rep(T,"assertTrue(aiDecision is FirewallDecision.Deny)","assertTrue(aiDecision is FirewallDecision.Allow)")
rep(T,"assertTrue(wikiDecision is FirewallDecision.Deny)","assertTrue(wikiDecision is FirewallDecision.Allow)")
rep(T,"""        assertFalse(
            controller.allowsExternalAiCall(
                strictPrivacyMode = true,
                onlineModeEnabled = true,
                connectivity = onlineNet,
                message = "Explain gravity"
            )
        )""","""        assertTrue(controller.allowsExternalAiCall(
            strictPrivacyMode = true, onlineModeEnabled = true,
            connectivity = onlineNet, message = "Explain gravity"
        ))
        assertFalse(controller.allowsExternalAiCall(
            strictPrivacyMode = true, onlineModeEnabled = false,
            connectivity = onlineNet, message = "Explain gravity"
        ))""")
rep(T,"normal online mode allows safe non-personal prompt and blocks personal or credential data","strict privacy online opt in allows safe prompts and blocks personal or credential data")
BT="laptop-companion/tests/server-and-privacy.test.ts"
p=R/BT;s=p.read_text(encoding="utf-8");q=chr(96)
pattern=r"test\('POST /api/assistant/chat blocks requests when strictPrivacyMode is true',[\s\S]*?^\}\);"
replacement="test('POST /api/assistant/chat requires explicit online opt-in while Strict Privacy stays ON', async () => {\n  const blocked = await fetch("+q+chr(36)+"{baseUrl}/api/assistant/chat"+q+", { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ message: 'What is photosynthesis?', strictPrivacyMode: true }) });\n  assert.equal(blocked.status, 403);\n  const optedIn = await fetch("+q+chr(36)+"{baseUrl}/api/assistant/chat"+q+", { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ message: 'What is photosynthesis?', strictPrivacyMode: true, onlineModeEnabled: true }) });\n  assert.ok(optedIn.status === 503 || optedIn.status === 200);\n});"
s,n=re.subn(pattern,lambda _:replacement,s,count=1,flags=re.M)
if n!=1: raise SystemExit("Backend strict-mode test block not found")
p.write_text(s,encoding="utf-8")
rep(BT,"""      strictPrivacyMode: false,
    }),
  });
  assert.equal(res.status, 422);""","""      strictPrivacyMode: true,
      onlineModeEnabled: true,
    }),
  });
  assert.equal(res.status, 422);""",2)
rep(BT,"""      strictPrivacyMode: false,
      mode: 'chat',""","""      strictPrivacyMode: true,
      onlineModeEnabled: true,
      mode: 'chat',""")
D="docs/PRIVACY_AND_DATA_FLOW_AUDIT.md"
with (R/D).open("a",encoding="utf-8") as f:
 f.write("""
## Strict Privacy + Explicit Safe Online Mode (2026-12-13)
- Strict Privacy remains permanently ON as a local private-data firewall; it does not mean the phone has no internet access.
- Online Mode is a separate explicit Owner opt-in. When OFF, no cloud AI or CHITTI-initiated web lookup is allowed.
- When ON, only the current user-entered text query is sent after local checks reject credentials, financial data, phone numbers, and references to private phone content.
- No microphone audio, wake-word audio, chat history, contacts, SMS, notification content, call logs, selected media, screenshots, or accessibility screen contents are attached to cloud requests.
- Cloud providers necessarily receive the approved text prompt to process it; HTTPS protects it in transit but does not make the provider unable to see it. Provider retention/processing is governed by that provider's policy.
- Cloud AI output remains non-authoritative. It cannot directly execute device actions; local CHITTI command validation and user confirmation remain required.
""")
checks={
"firewall no blanket block":"if (strictPrivacyMode) {\n            return FirewallDecision.Deny" not in (R/F).read_text(),
"explicit online opt in":"if (!onlineModeEnabled)" in (R/F).read_text(),
"preference independent":"onlineModeEnabled = prefs[Keys.ONLINE_MODE] ?: false" in (R/P).read_text(),
"online switch enabled":"enabled = true,\n                        onCheckedChange = onToggleOnlineMode" in (R/U).read_text(),
"client sends consent":'put("onlineModeEnabled", request.onlineModeEnabled)' in (R/N).read_text(),
"server requires consent":"body.onlineModeEnabled !== true" in (R/S).read_text(),
"unit test covers strict+cloud":"strict privacy remains on while explicit safe online requests are allowed" in (R/T).read_text()
}
for k,v in checks.items(): print(("PASS: " if v else "FAIL: ")+k)
if not all(checks.values()): raise SystemExit("Safe cloud patch verification failed")
print("All safe-cloud patch checks passed.")
