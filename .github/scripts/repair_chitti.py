#!/usr/bin/env python3
"""Apply narrowly scoped CHITTI regression fixes before CI validation."""
from pathlib import Path
import sys

root = Path(sys.argv[1])
nlu = root / "app/src/main/java/com/chitti/assistant/nlu/IntentUnderstandingEngine.kt"
scam = root / "app/src/main/java/com/chitti/assistant/core/safety/ScamGuard.kt"

def replace_once(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"Expected exactly one patch target in {path}, found {count}")
    path.write_text(text.replace(old, new, 1), encoding="utf-8")

replace_once(
    nlu,
    '                    normalized.contains("meeku")\n',
    '                    normalized.contains("meeku") ||\n                    normalized.contains("evaru")\n',
)
replace_once(
    nlu,
    '''                    normalized.startsWith("who is ") || normalized.startsWith("what is ") ->
                        ParsedIntent.KnowledgeLookup(
                            original.substringAfter("is ").trim()
                        )
''',
    '''                    (normalized.startsWith("who is ") || normalized.startsWith("what is ")) &&
                        !normalized.contains("your name") &&
                        !normalized.contains("time") &&
                        !normalized.startsWith("who is your ") ->
                        ParsedIntent.KnowledgeLookup(
                            original.substringAfter("is ").trim()
                        )
''',
)
replace_once(
    scam,
    '        android.Manifest.permission.CALL_PHONE ->\n',
    '        android.Manifest.permission.CALL_PHONE,\n        "CALL_PHONE" ->\n',
)
replace_once(
    scam,
    '        android.Manifest.permission.SEND_SMS ->\n',
    '        android.Manifest.permission.SEND_SMS,\n        "SEND_SMS" ->\n',
)
replace_once(
    scam,
    '        android.Manifest.permission.READ_SMS ->\n',
    '        android.Manifest.permission.READ_SMS,\n        "READ_SMS" ->\n',
)
print("Applied 5 guarded CHITTI regression fixes.")
