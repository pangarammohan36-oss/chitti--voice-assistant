#!/usr/bin/env python3
from pathlib import Path
import sys

root = Path(sys.argv[1])

def patch(rel, old, new):
    p = root / rel
    s = p.read_text(encoding="utf-8")
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"{rel}: expected one match, got {n}")
    p.write_text(s.replace(old, new, 1), encoding="utf-8")

nlu = "app/src/main/java/com/chitti/assistant/nlu/IntentUnderstandingEngine.kt"
patch(nlu,
'''val mentionsMonitor = normalized.contains("monitoring") || normalized.contains("health check") || normalized.contains("health monitor")''',
'''val mentionsMonitor = normalized.contains("monitor") || normalized.contains("health check") || normalized.contains("health monitor")''')
patch(nlu,
'''                    "who is the boss", "who is boss"
                )''',
'''                    "who is the boss", "who is boss",
                    "founder evaru", "owner evaru", "ceo evaru", "boss evaru"
                )''')
patch(nlu,
'''                    normalized.startsWith("who is ") || normalized.startsWith("what is ") ->
                        ParsedIntent.KnowledgeLookup(
                            original.substringAfter("is ").trim()
                        )''',
'''                    (normalized.startsWith("who is ") || normalized.startsWith("what is ")) &&
                        !normalized.contains("your name") &&
                        !normalized.contains("time") &&
                        !normalized.contains("date") &&
                        !normalized.contains("samayam") ->
                        ParsedIntent.KnowledgeLookup(
                            original.substringAfter("is ").trim()
                        )''')

scam = "app/src/main/java/com/chitti/assistant/core/safety/ScamGuard.kt"
patch(scam,
'''        android.Manifest.permission.CALL_PHONE ->
            "Phone Call:''',
'''        android.Manifest.permission.CALL_PHONE,
        "CALL_PHONE" ->
            "Phone Call:''')
patch(scam,
'''        android.Manifest.permission.SEND_SMS ->
            "Send SMS:''',
'''        android.Manifest.permission.SEND_SMS,
        "SEND_SMS" ->
            "Send SMS:''')
patch(scam,
'''        android.Manifest.permission.READ_SMS ->
            "Read SMS:''',
'''        android.Manifest.permission.READ_SMS,
        "READ_SMS" ->
            "Read SMS:''')
print("Applied six targeted fixes for the four verified regression failures.")
