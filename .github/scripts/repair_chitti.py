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
# Bank privacy hardening: remove inbox access and gate notifications before extras.
patch("app/src/main/AndroidManifest.xml",
'''    <uses-permission android:name="android.permission.READ_SMS" />\n''',
"")

def replace_between(rel, start, end, replacement):
    p = root / rel
    s = p.read_text(encoding="utf-8")
    a = s.find(start)
    b = s.find(end, a + len(start))
    if a < 0 or b < 0:
        raise SystemExit(f"{rel}: could not locate replacement boundaries")
    p.write_text(s[:a] + replacement + s[b:], encoding="utf-8")

sms_reader = """package com.chitti.assistant.execution

import android.content.Context

/**
 * Privacy-first SMS policy: CHITTI never queries the device SMS provider.
 * READ_SMS is intentionally absent from the manifest.
 */
data class NonFinancialSmsPreview(val sender: String, val snippet: String, val timestampMs: Long)
data class SmsReadResult(val messages: List<NonFinancialSmsPreview>, val skippedSensitiveCount: Int)

/** Pure text filter for selected-message handoffs and tests; it never reads the inbox. */
object SmsPrivacyFilter {
    private val blockedSenderTokens = listOf(
        "hdfc", "sbi", "icici", "axis", "kotak", "canara", "bob", "pnb", "unionbank",
        "yesbank", "indus", "idfc", "rbl", "federal", "paytm", "phonepe", "gpay",
        "googlepay", "bhim", "npci", "cred", "mobikwik", "freecharge", "amazonpay",
        "razorpay", "cashfree", "uidai", "aadhaar", "epfo", "bank", "upi", "otp",
        "card", "loan", "fin"
    )
    private val sensitiveCues = listOf(
        "otp", "one time password", "one-time password", "verification code", "auth code",
        "debited", "credited", "avl bal", "available balance", "account balance",
        "bank balance", "mini statement", "passbook", "ifsc", "upi", "utr", "neft",
        "imps", "rtgs", "txn", "transaction", "cvv", "mpin", "tpin", "atm pin",
        "debit card", "credit card", "card ending", "spent rs", "paid rs", "received rs",
        "rs.", "inr ", "emi", "mandate", "autopay"
    )

    fun isFinancialOrSensitiveSms(sender: String?, body: String?): Boolean {
        val cleanSender = sender?.trim().orEmpty()
        val cleanBody = body?.trim().orEmpty()
        if (cleanSender.isEmpty() || cleanBody.isEmpty()) return true
        val senderLower = cleanSender.lowercase(java.util.Locale.ROOT)
        if (blockedSenderTokens.any { senderLower.contains(it) }) return true
        val bodyLower = cleanBody.lowercase(java.util.Locale.ROOT)
        if (sensitiveCues.any { bodyLower.contains(it) }) return true
        return !com.chitti.assistant.core.privacy.PrivacyFirewall()
            .evaluateOutboundText(cleanBody, allowPersonalReferences = true).isAllowed
    }

    fun filterNonFinancialSms(rawEntries: List<NonFinancialSmsPreview>, maxCount: Int = 5): SmsReadResult {
        val safe = mutableListOf<NonFinancialSmsPreview>()
        var skipped = 0
        for (entry in rawEntries) {
            if (isFinancialOrSensitiveSms(entry.sender, entry.snippet)) skipped++
            else if (safe.size < maxCount) safe += entry.copy(
                sender = entry.sender.trim().take(40),
                snippet = entry.snippet.trim().replace(Regex("\\\\s+"), " ").take(140)
            )
        }
        return SmsReadResult(safe, skipped)
    }
}

class SmsInboxReader(context: Context) {
    @Suppress("unused")
    private val appContext = context.applicationContext

    /** Always false: CHITTI deliberately has no permission to read the inbox. */
    fun hasReadSmsPermission(): Boolean = false

    /** No ContentResolver / Telephony SMS query is permitted in this app. */
    fun readRecentNonFinancialSms(maxScan: Int = 25, maxResults: Int = 5): Result<SmsReadResult> =
        Result.failure(SecurityException(
            "CHITTI does not access the SMS inbox. Open Messages and explicitly share only a message you choose."
        ))
}
"""
(root / "app/src/main/java/com/chitti/assistant/execution/SmsInboxReader.kt").write_text(sms_reader, encoding="utf-8")

replace_between(
    "app/src/main/java/com/chitti/assistant/ui/AssistantViewModel.kt",
    "    private fun handleReadSmsIntent(commandText: String, replyLocale: String) {",
    "    private fun handleExternalSearchHandoff(",
'''    private fun handleReadSmsIntent(commandText: String, replyLocale: String) {
        val msg = "For bank privacy, CHITTI never scans your Messages inbox. Open Messages and explicitly share only the message you want CHITTI to handle. SMS sending remains available with confirmation."
        recordTrace(commandText, "READ_SMS", "User-selected message only", msg, isSuccess = true)
        respondWith(msg, replyLocale)
    }

    private fun readAndPresentNonFinancialSms(commandText: String, replyLocale: String) {
        val msg = "CHITTI inbox reading is disabled to protect bank SMS and OTPs. Share a specific message manually if you want CHITTI to process it."
        recordTrace(commandText, "READ_SMS", "No inbox access", msg, isSuccess = true)
        respondWith(msg, replyLocale)
    }

'''
)

patch("app/src/main/java/com/chitti/assistant/privacy/PermissionManager.kt",
'''    fun hasReadSmsPermission(): Boolean =
        ContextCompat.checkSelfPermission(appContext, Manifest.permission.READ_SMS) == PackageManager.PERMISSION_GRANTED
''',
'''    fun hasReadSmsPermission(): Boolean = false // READ_SMS is deliberately absent from the manifest.
''')

patch("app/src/main/java/com/chitti/assistant/privacy/PermissionManager.kt",
'''                key = "read_sms",
                title = "Read SMS (Non-Financial Messages Only)",
                statusLabel = if (readSmsGranted) "Granted" else "Optional (Grant when asking to read SMS)",
                isGranted = readSmsGranted,
                explanation = "Used ONLY on explicit read-SMS requests in RAM; all bank, UPI, OTP, and financial SMS are automatically skipped."''',
'''                key = "read_sms",
                title = "SMS Inbox Privacy (No Inbox Access)",
                statusLabel = "Protected (CHITTI cannot scan Messages)",
                isGranted = true,
                explanation = "CHITTI does not request READ_SMS and never scans your inbox. SMS sending remains available after confirmation. Selected-message sharing is not enabled until its receiver is implemented and tested."''')

patch("app/src/main/java/com/chitti/assistant/notifications/ChittiNotificationListenerService.kt",
'''    private fun toSafeSummary(sbn: StatusBarNotification): NotificationSummaryUi? {
        val extras = sbn.notification?.extras ?: return null''',
'''    private fun toSafeSummary(sbn: StatusBarNotification): NotificationSummaryUi? {
        // Gate package identity and the explicit allowlist BEFORE reading notification extras.
        val sourcePackage = sbn.packageName
        if (sourcePackage.isNullOrBlank()) return null
        if (com.chitti.assistant.core.safety.SafetyManager.isProtectedPackage(sourcePackage)) return null
        if (!allowedPackages.contains(sourcePackage)) return null
        val extras = sbn.notification?.extras ?: return null''')

patch("app/src/main/java/com/chitti/assistant/core/safety/SafetyManager.kt",
'''        fun isProtectedPackage(packageName: String?): Boolean {
            if (packageName.isNullOrBlank()) return true
            val lower = packageName.trim().lowercase(Locale.ROOT)
            if (lower == "unknown") return true
            if (SENSITIVE_PACKAGE_BLOCKLIST.contains(lower)) return true
            return SENSITIVE_KEYWORDS_IN_PACKAGE.any { lower.contains(it) }
        }''',
'''        fun isProtectedPackage(packageName: String?): Boolean {
            if (packageName.isNullOrBlank()) return true
            val lower = packageName.trim().lowercase(Locale.ROOT)
            if (lower == "unknown") return true
            if (SENSITIVE_PACKAGE_BLOCKLIST.contains(lower)) return true
            return SENSITIVE_KEYWORDS_IN_PACKAGE.any { lower.contains(it) }
        }

        /** Browser surfaces may host web banking; block accessibility inspection, not launching. */
        fun isAccessibilityProtectedPackage(packageName: String?): Boolean {
            if (isProtectedPackage(packageName)) return true
            val lower = packageName?.trim()?.lowercase(Locale.ROOT) ?: return true
            val browserPackages = setOf(
                "com.android.chrome", "com.chrome.beta", "com.chrome.dev",
                "org.mozilla.firefox", "org.mozilla.firefox_beta",
                "com.microsoft.emmx", "com.brave.browser", "com.opera.browser",
                "com.sec.android.app.sbrowser", "com.duckduckgo.mobile.android",
                "com.google.android.webview"
            )
            return lower in browserPackages || lower.contains("browser") ||
                lower.contains("chrome") || lower.contains("firefox") || lower.contains("webview")
        }''')

patch("app/src/main/java/com/chitti/assistant/core/privacy/PrivacyFirewall.kt",
'''        if (SafetyManager.isProtectedPackage(packageName)) {''',
'''        if (SafetyManager.isAccessibilityProtectedPackage(packageName)) {''')

# Record the exact scope and the still-pending explicit-share feature.
docs = root / "docs/PRIVACY_AND_DATA_FLOW_AUDIT.md"
with docs.open("a", encoding="utf-8") as out:
    out.write("""
\n## Bank SMS and financial notification hardening (2026-12-07)
- Removed READ_SMS from the Android manifest; CHITTI no longer has permission to scan the SMS inbox.
- Replaced SmsInboxReader with a deny-by-design adapter that never queries ContentResolver or Telephony.Sms.
- SMS sending remains separate and user-confirmed.
- Notification source package and explicit allowlist are checked before notification extras/title/body are accessed.
- Browser/WebView packages are denied for Accessibility inspection because they can host web banking; launching browsers remains available.
- Selected-message share receiver is NOT implemented in this change and must not be described as working until separately built and tested.
- GitHub Actions unit tests, lint, and APK build are required before installation.
""")
print("Applied bank-privacy hardening: no inbox scan, pre-read notification package gate, and browser accessibility guard.")


# Local-only app notifications stay separate from External AI; user allowlist is required.
## Strict Privacy Mode continues to block network/AI egress, but does not disable an
## explicitly enabled, app-allowlisted local notification reader.
patch("app/src/main/java/com/chitti/assistant/notifications/ChittiNotificationListenerService.kt",
'''        if (sbn == null || strictPrivacyMode || !monitoringEnabled) return''',
'''        if (sbn == null || !monitoringEnabled) return''')
patch("app/src/main/java/com/chitti/assistant/notifications/ChittiNotificationListenerService.kt",
'''        if (strictPrivacyMode || !monitoringEnabled) {''',
'''        if (!monitoringEnabled) {''')
patch("app/src/main/java/com/chitti/assistant/notifications/ChittiNotificationListenerService.kt",
'''            monitoringEnabled = enabled && !strictPrivacy''',
'''            monitoringEnabled = enabled''')
patch("app/src/main/java/com/chitti/assistant/notifications/ChittiNotificationListenerService.kt",
'''            if (strictPrivacy || !enabled) {''',
'''            if (!enabled) {''')
patch("app/src/main/java/com/chitti/assistant/core/privacy/PrivacyFirewall.kt",
'''        if (strictPrivacyMode) {
            return FirewallDecision.Deny("Notification monitoring disabled in Strict Privacy Mode.", "STRICT_PRIVACY")
        }
        if (!monitoringEnabled) {''',
'''        // Strict Privacy Mode blocks external network/AI routes, not explicitly enabled
        // local-only reads from the user's app allowlist.
        if (!monitoringEnabled) {''')
patch("app/src/main/java/com/chitti/assistant/core/safety/SafetyManager.kt",
'''        val SENSITIVE_PACKAGE_BLOCKLIST: Set<String> = setOf(
''',
'''        val SENSITIVE_PACKAGE_BLOCKLIST: Set<String> = setOf(
            "com.google.android.apps.messaging", // Google Messages: may contain bank SMS/OTPs
            "com.android.messaging", // AOSP Messages
            "com.android.mms", // legacy SMS/MMS
            "com.samsung.android.messaging", // Samsung Messages
            "com.google.android.talk", // Google Chat is not an SMS inbox; conservative block
''')
patch("app/src/main/java/com/chitti/assistant/ui/AssistantViewModel.kt",
'''        if (enabled && _uiState.value.strictPrivacyMode) {
            _uiState.update {
                it.copy(errorDetail = "Strict Privacy Mode blocks Notification Summaries. Turn OFF Strict Privacy Mode to use allowlisted summaries.")
            }
            return
        }
        viewModelScope.launch { preferences.setNotificationMonitoringEnabled(enabled) }
        val strict = _uiState.value.strictPrivacyMode
        notificationAccessController.updateUserConfig(
            enabled = enabled && !strict,
            strictPrivacyMode = strict,''',
'''        viewModelScope.launch { preferences.setNotificationMonitoringEnabled(enabled) }
        val strict = _uiState.value.strictPrivacyMode
        notificationAccessController.updateUserConfig(
            enabled = enabled,
            strictPrivacyMode = strict,''')
patch("app/src/main/java/com/chitti/assistant/ui/AssistantViewModel.kt",
'''        if (!enabled || strict) {
            notificationAccessController.clearAll()
            privateContactTokensRam.clear()
            _uiState.update {
                it.copy(
                    notificationMonitoringEnabled = false,
                    notificationSummaries = emptyList(),
                    privateContactTokensRam = emptySet()
                )
            }
            recordTrace("Disable Notification Summaries", "NOTIFICATIONS", "NotificationListener", "Stopped & cleared notification references from active state", isSuccess = true)
        } else {
            _uiState.update { it.copy(notificationMonitoringEnabled = true) }''',
'''        if (!enabled) {
            notificationAccessController.clearAll()
            privateContactTokensRam.clear()
            _uiState.update {
                it.copy(
                    notificationMonitoringEnabled = false,
                    notificationSummaries = emptyList(),
                    privateContactTokensRam = emptySet()
                )
            }
            recordTrace("Disable Notification Summaries", "NOTIFICATIONS", "NotificationListener", "Stopped & cleared notification references from active state", isSuccess = true)
        } else {
            _uiState.update { it.copy(notificationMonitoringEnabled = true) }''')
patch("app/src/main/java/com/chitti/assistant/ui/AssistantViewModel.kt",
'''                notificationMonitoringEnabled = if (enabled) false else it.notificationMonitoringEnabled,
                usageStats = if (enabled) emptyList() else it.usageStats,''',
'''                notificationMonitoringEnabled = it.notificationMonitoringEnabled,
                usageStats = if (enabled) emptyList() else it.usageStats,''')
patch("app/src/main/java/com/chitti/assistant/ui/AssistantViewModel.kt",
'''                notificationSummaries = if (enabled) emptyList() else it.notificationSummaries,
                privateContactTokensRam = if (enabled) emptySet() else it.privateContactTokensRam,''',
'''                notificationSummaries = it.notificationSummaries,
                privateContactTokensRam = it.privateContactTokensRam,''')
patch("app/src/main/java/com/chitti/assistant/ui/AssistantViewModel.kt",
'''                statusHeadline = if (enabled) {
                    "Strict Privacy Mode ON (all external network & background monitors stopped)"''',
'''                statusHeadline = if (enabled) {
                    "Strict Privacy Mode ON (External AI/network blocked; opted-in local messaging stays on-device)"''')


# Update regression expectations: Strict Privacy blocks cloud/AI egress, not explicitly
# allowlisted local WhatsApp/Instagram notification reading.
patch("app/src/test/java/com/chitti/assistant/monitoring/AppUsageAndNotificationFilterTest.kt",
'''        // Strict Privacy Mode blocks all notifications
        assertNull(
            NotificationPrivacyFilter.sanitizeOrReject(
                key = "k3",
                packageName = "com.google.android.calendar",
                appName = "Calendar",
                rawTitle = "Team standup",
                rawBody = "Room 2B",
                postedAtMs = 1000L,
                monitoringEnabled = true,
                strictPrivacyMode = true,
                allowedPackages = setOf("com.google.android.calendar")
            )
        )''',
'''        // Strict Privacy still permits explicitly allowlisted local-only notifications.
        assertNotNull(
            NotificationPrivacyFilter.sanitizeOrReject(
                key = "k3",
                packageName = "com.whatsapp",
                appName = "WhatsApp",
                rawTitle = "Ravi",
                rawBody = "Meet at 5",
                postedAtMs = 1000L,
                monitoringEnabled = true,
                strictPrivacyMode = true,
                allowedPackages = setOf("com.whatsapp")
            )
        )''')
patch("app/src/test/java/com/chitti/assistant/monitoring/AppUsageAndNotificationFilterTest.kt",
'''        // Disabled state blocks notifications''',
'''        // Instagram notifications are also available locally when explicitly allowlisted.
        assertNotNull(
            NotificationPrivacyFilter.sanitizeOrReject(
                key = "k-instagram",
                packageName = "com.instagram.android",
                appName = "Instagram",
                rawTitle = "Ravi",
                rawBody = "Sent you a message",
                postedAtMs = 1000L,
                monitoringEnabled = true,
                strictPrivacyMode = true,
                allowedPackages = setOf("com.instagram.android")
            )
        )

        // Default Messages/SMS apps are blocked before their notification extras are read.
        assertNull(
            NotificationPrivacyFilter.sanitizeOrReject(
                key = "k-sms",
                packageName = "com.google.android.apps.messaging",
                appName = "Messages",
                rawTitle = "Bank",
                rawBody = "OTP 123456",
                postedAtMs = 1000L,
                monitoringEnabled = true,
                strictPrivacyMode = true,
                allowedPackages = setOf("com.google.android.apps.messaging")
            )
        )

        // Disabled state blocks notifications''')


# 2026-12-07 deep privacy audit hardening.
patch("app/src/main/java/com/chitti/assistant/core/safety/SafetyManager.kt",
'''        /** Browser surfaces may host web banking; block accessibility inspection, not launching. */
        fun isAccessibilityProtectedPackage(packageName: String?): Boolean {
            if (isProtectedPackage(packageName)) return true
            val lower = packageName?.trim()?.lowercase(Locale.ROOT) ?: return true
            val browserPackages = setOf(
                "com.android.chrome", "com.chrome.beta", "com.chrome.dev",
                "org.mozilla.firefox", "org.mozilla.firefox_beta",
                "com.microsoft.emmx", "com.brave.browser", "com.opera.browser",
                "com.sec.android.app.sbrowser", "com.duckduckgo.mobile.android",
                "com.google.android.webview"
            )
            return lower in browserPackages || lower.contains("browser") ||
                lower.contains("chrome") || lower.contains("firefox") || lower.contains("webview")
        }''',
'''        /** Only explicitly reviewed non-financial apps may expose screen nodes to Accessibility. */
        fun isLocalMessagingPackage(packageName: String?): Boolean {
            if (packageName.isNullOrBlank()) return false
            return packageName.trim().lowercase(Locale.ROOT) in setOf(
                "com.whatsapp",
                "com.instagram.android"
            )
        }

        /** Default-deny screen-reading: only WhatsApp and Instagram are currently approved. */
        fun isAccessibilityProtectedPackage(packageName: String?): Boolean =
            !isLocalMessagingPackage(packageName)''')

patch("app/src/main/java/com/chitti/assistant/notifications/ChittiNotificationListenerService.kt",
'''        val sourcePackage = sbn.packageName
        if (sourcePackage.isNullOrBlank()) return null
        if (com.chitti.assistant.core.safety.SafetyManager.isProtectedPackage(sourcePackage)) return null
        if (!allowedPackages.contains(sourcePackage)) return null''',
'''        val sourcePackage = sbn.packageName
        if (sourcePackage.isNullOrBlank()) return null
        if (!com.chitti.assistant.core.safety.SafetyManager.isLocalMessagingPackage(sourcePackage)) return null
        if (com.chitti.assistant.core.safety.SafetyManager.isProtectedPackage(sourcePackage)) return null
        if (!allowedPackages.contains(sourcePackage)) return null''')

patch("app/src/main/java/com/chitti/assistant/notifications/ChittiNotificationListenerService.kt",
''' * 1) Strict Privacy Mode is OFF,
 * 2) User enables Notification Summaries,
 * 3) User grants Notification Access in Android Settings, AND
 * 4) Package is explicitly present in user's Notification Allowlist (`allowedPackages`).''',
''' * 1) User enables Notification Summaries,
 * 2) User grants Notification Access in Android Settings,
 * 3) Package is WhatsApp or Instagram (fixed safe-app allowlist), AND
 * 4) Package is explicitly present in the user's Notification Allowlist.
 * Strict Privacy Mode blocks network/AI egress but permits this explicit local-only path.''')

patch("app/src/main/java/com/chitti/assistant/core/privacy/PrivacyFirewall.kt",
'''        if (packageName.isNullOrBlank()) {
            return FirewallDecision.Deny("Notification package unidentified; failing closed.", "UNIDENTIFIED_PKG")
        }
        if (SafetyManager.isProtectedPackage(packageName) || SafetyManager.isUserBlocked(packageName)) {''',
'''        if (packageName.isNullOrBlank()) {
            return FirewallDecision.Deny("Notification package unidentified; failing closed.", "UNIDENTIFIED_PKG")
        }
        if (!SafetyManager.isLocalMessagingPackage(packageName)) {
            return FirewallDecision.Deny("Only WhatsApp and Instagram local notifications are eligible.", "UNAPPROVED_NOTIFICATION_APP")
        }
        if (SafetyManager.isProtectedPackage(packageName) || SafetyManager.isUserBlocked(packageName)) {''')

patch("app/src/main/java/com/chitti/assistant/ui/AssistantViewModel.kt",
'''        if (SafetyManager.isProtectedPackage(packageName)) {
            _uiState.update {
                it.copy(errorDetail = "Blocked: Banking, UPI, wallet, and authentication apps can never be allowlisted.")
            }
            return
        }''',
'''        if (!SafetyManager.isLocalMessagingPackage(packageName) || SafetyManager.isProtectedPackage(packageName)) {
            _uiState.update {
                it.copy(errorDetail = "Only WhatsApp and Instagram can be allowlisted for local notification reading. Banking, UPI, wallet, SMS, and all other apps are blocked.")
            }
            return
        }''')

patch("app/src/main/java/com/chitti/assistant/core/privacy/NonSensitivePreferences.kt",
'''            notificationMonitoringEnabled = if (strict) false else (prefs[Keys.NOTIFICATION_MONITORING] ?: false),''',
'''            // Explicitly opted-in WhatsApp/Instagram notifications remain local-only in Strict Privacy Mode.
            notificationMonitoringEnabled = prefs[Keys.NOTIFICATION_MONITORING] ?: false,''')

patch("app/src/main/java/com/chitti/assistant/core/privacy/NonSensitivePreferences.kt",
'''                it[Keys.NOTIFICATION_MONITORING] = false
''',
'''                // Preserve the separate local-only WhatsApp/Instagram notification opt-in.
''')

patch("app/src/main/java/com/chitti/assistant/core/privacy/NonSensitivePreferences.kt",
'''    suspend fun setNotificationMonitoringEnabled(enabled: Boolean) {
        dataStore.edit {
            val strict = it[Keys.STRICT_PRIVACY] ?: true
            it[Keys.NOTIFICATION_MONITORING] = if (strict) false else enabled
        }
    }''',
'''    suspend fun setNotificationMonitoringEnabled(enabled: Boolean) {
        // This controls only the fixed WhatsApp/Instagram local-only notification path.
        dataStore.edit { it[Keys.NOTIFICATION_MONITORING] = enabled }
    }''')

patch("app/src/main/java/com/chitti/assistant/ui/AssistantViewModel.kt",
'''        if (enabled) {
            runCatching { appContext.stopService(Intent(appContext, WakeWordForegroundService::class.java)) }
            healthScheduler.disableMonitoring()
            notificationAccessController.clearAll()
        }''',
'''        if (enabled) {
            runCatching { appContext.stopService(Intent(appContext, WakeWordForegroundService::class.java)) }
            healthScheduler.disableMonitoring()
            // Keep only the separately opted-in, fixed WhatsApp/Instagram local notification path.
        }''')

patch("app/src/main/java/com/chitti/assistant/ui/AssistantViewModel.kt",
'''                }
            )
        }
    }

    fun onOnlineModeChanged(enabled: Boolean) {''',
'''                }
            )
        }
        notificationAccessController.updateUserConfig(
            enabled = _uiState.value.notificationMonitoringEnabled,
            strictPrivacyMode = enabled,
            allowedPackages = _uiState.value.notificationAllowedPackages,
            privateContactTokensRam = _uiState.value.privateContactTokensRam
        )
    }

    fun onOnlineModeChanged(enabled: Boolean) {''')

patch("app/src/main/java/com/chitti/assistant/ui/screens/VoiceAssistantScreen.kt",
'''                            "Default-deny: only explicitly allowlisted non-banking apps are read in RAM. OTPs, financial cues, hidden senders, and private contacts are always dropped.",''',
'''                            "Strict local-only allowlist: WhatsApp and Instagram only. SMS apps, banking/UPI apps, browsers, and all other apps are blocked before notification text is read. Nothing is sent to External AI.",''')

patch("app/src/main/java/com/chitti/assistant/ui/screens/VoiceAssistantScreen.kt",
'''                        enabled = !uiState.strictPrivacyMode,
                        onCheckedChange = onToggleNotificationMonitoring''',
'''                        enabled = true,
                        onCheckedChange = onToggleNotificationMonitoring''')

patch("app/src/main/java/com/chitti/assistant/ui/screens/VoiceAssistantScreen.kt",
'''                        .filter { !it.isSystemProtected && !it.isBlockedByUser }
                        .take(12)''',
'''                        .filter {
                            it.packageName in setOf("com.whatsapp", "com.instagram.android") &&
                                !it.isSystemProtected && !it.isBlockedByUser
                        }
                        .take(12)''')

patch("app/src/main/java/com/chitti/assistant/ui/screens/VoiceAssistantScreen.kt",
'''                if (uiState.notificationMonitoringEnabled && !uiState.strictPrivacyMode) {''',
'''                if (uiState.notificationMonitoringEnabled) {''')

patch("app/src/main/java/com/chitti/assistant/ui/AssistantViewModel.kt",
'''        launchAiRequest(prompt, mode, replyLocale, steps)
    }

    private fun launchAiRequest(''',
'''        // Require fresh approval for every exact single-turn prompt; cancel sends nothing.
        pendingSecondaryExecutor = null
        pendingActionExecutor = {
            launchAiRequest(prompt.take(2000), mode, replyLocale, steps)
        }
        _uiState.update {
            it.copy(
                pendingConfirmation = PendingConfirmation(
                    actionId = UUID.randomUUID().toString(),
                    kind = ConfirmationKind.EXTERNAL_PRIVACY_HANDOFF,
                    riskTier = RiskTier.MEDIUM,
                    title = "Send this question to External AI?",
                    description = "Only the exact text shown below will be sent. No contacts, messages, notifications, photos, screen contents, or chat history are attached. Do NOT approve if it contains personal, banking, OTP, PIN, password, or private information.",
                    targetDisplay = externalAiProvider.providerInfo.displayName,
                    payloadPreview = prompt.take(2000),
                    confirmLabel = "Approve & Send"
                ),
                statusHeadline = "Waiting for your approval before External AI"
            )
        }
    }

    private fun launchAiRequest(''')


# Regression alignment and embedded-webview guard for the narrow Accessibility allowlist.
patch("app/src/main/java/com/chitti/assistant/core/safety/SafetyManager.kt",
'''        /** Default-deny screen-reading: only WhatsApp and Instagram are currently approved. */
        fun isAccessibilityProtectedPackage(packageName: String?): Boolean =
            !isLocalMessagingPackage(packageName)''',
'''        /** Default-deny screen-reading: only reviewed native app surfaces are approved. */
        fun isAccessibilityProtectedPackage(packageName: String?): Boolean {
            if (packageName.isNullOrBlank()) return true
            return packageName.trim().lowercase(Locale.ROOT) !in setOf(
                "com.whatsapp",
                "com.instagram.android",
                "com.google.android.youtube"
            )
        }''')

patch("app/src/main/java/com/chitti/assistant/accessibility/ChittiAccessibilityService.kt",
'''        val sampledTexts = mutableListOf<String>()
        var hasSensitiveInput = false
        scanForProtectedSignals(root, sampledTexts) { isSensitive ->''',
'''        // Inspect node class metadata only; never read text from embedded browser/WebView surfaces.
        if (containsWebViewSurface(root)) {
            return "Accessibility screen reading is blocked on embedded web content and WebViews."
        }

        val sampledTexts = mutableListOf<String>()
        var hasSensitiveInput = false
        scanForProtectedSignals(root, sampledTexts) { isSensitive ->''')

patch("app/src/main/java/com/chitti/assistant/accessibility/ChittiAccessibilityService.kt",
'''    private fun scanForProtectedSignals(
        node: AccessibilityNodeInfo,
        samples: MutableList<String>,
        onSensitiveInputFound: (Boolean) -> Unit
    ) {''',
'''    private fun containsWebViewSurface(node: AccessibilityNodeInfo): Boolean {
        val className = node.className?.toString()?.lowercase(Locale.ROOT).orEmpty()
        if (className.contains("webview")) return true
        for (i in 0 until node.childCount) {
            val child = node.getChild(i) ?: continue
            if (containsWebViewSurface(child)) return true
        }
        return false
    }

    private fun scanForProtectedSignals(
        node: AccessibilityNodeInfo,
        samples: MutableList<String>,
        onSensitiveInputFound: (Boolean) -> Unit
    ) {''')

patch("app/src/test/java/com/chitti/assistant/monitoring/AppUsageAndNotificationFilterTest.kt",
'''        // Safe allowlisted non-sensitive notification passes with redacted body omitted
        val safe = NotificationPrivacyFilter.sanitizeOrReject(
            key = "k7",
            packageName = "com.google.android.calendar",
            appName = "Calendar",
            rawTitle = "Team standup in 15 mins",
            rawBody = "Room 2B",
            postedAtMs = 1000L,
            monitoringEnabled = true,
            strictPrivacyMode = false,
            allowedPackages = setOf("com.google.android.calendar")
        )
        assertNotNull(safe)
        assertTrue(safe!!.titleSummary.contains("Team standup"))''',
'''        // Only explicitly allowlisted WhatsApp/Instagram local notifications pass.
        val safe = NotificationPrivacyFilter.sanitizeOrReject(
            key = "k7",
            packageName = "com.whatsapp",
            appName = "WhatsApp",
            rawTitle = "Ravi",
            rawBody = "Team standup in 15 mins",
            postedAtMs = 1000L,
            monitoringEnabled = true,
            strictPrivacyMode = true,
            allowedPackages = setOf("com.whatsapp")
        )
        assertNotNull(safe)
        assertTrue(safe!!.titleSummary.contains("Ravi"))''')

patch("app/src/main/java/com/chitti/assistant/ui/components/AccessibilityOnboardingDialog.kt",
'''Privacy Guardrails: CHITTI never enables Accessibility automatically, strictly blocks banking/UPI/password apps and password inputs, and stores zero screen content.''',
'''Privacy Guardrails: screen-reading is limited to WhatsApp, Instagram, and YouTube. All other apps, including banking/UPI apps, browsers, and embedded WebViews, are blocked before screen text is read.''')

patch("app/src/main/java/com/chitti/assistant/ui/screens/VoiceAssistantScreen.kt",
'''Banking, UPI, and password screens are blocked.''',
'''Screen-reading is limited to WhatsApp, Instagram, and YouTube. All other apps, banking/UPI apps, browsers, and embedded WebViews are blocked before screen text is read.''')


# Strict-mode local notification persistence and RAM-only message previews.
patch("app/src/main/java/com/chitti/assistant/ui/AssistantViewModel.kt",
'''                    notificationAccessController.clearAll()
                    privateContactTokensRam.clear()''',
'''                    // Keep the separate, explicitly opted-in WhatsApp/Instagram local-only notification path.
                    privateContactTokensRam.clear()''')

patch("app/src/main/java/com/chitti/assistant/ui/AssistantViewModel.kt",
'''                    enabled = prefs.notificationMonitoringEnabled && !strict,
                    strictPrivacyMode = strict,''',
'''                    enabled = prefs.notificationMonitoringEnabled,
                    strictPrivacyMode = strict,''')

patch("app/src/main/java/com/chitti/assistant/ui/AssistantViewModel.kt",
'''                        notificationMonitoringEnabled = prefs.notificationMonitoringEnabled && !strict,''',
'''                        notificationMonitoringEnabled = prefs.notificationMonitoringEnabled,''')

patch("app/src/main/java/com/chitti/assistant/ui/AssistantViewModel.kt",
'''                        notificationSummaries = if (strict || !prefs.notificationMonitoringEnabled) emptyList() else it.notificationSummaries,''',
'''                        notificationSummaries = if (!prefs.notificationMonitoringEnabled) emptyList() else it.notificationSummaries,''')

patch("app/src/main/java/com/chitti/assistant/core/model/AssistantModels.kt",
'''    val titleSummary: String,
    val postedAtMs: Long
)''',
'''    val titleSummary: String,
    val postedAtMs: Long,
    /** Short, sanitized message preview held only in RAM; never persisted or sent to External AI. */
    val messagePreview: String = ""
)''')

patch("app/src/main/java/com/chitti/assistant/notifications/ChittiNotificationListenerService.kt",
'''        val safeTitle = rawTitle!!
            .trim()
            .replace(standaloneDigitSequence, "••••")
            .take(60)

        return NotificationSummaryUi(
            key = key,
            packageName = cleanPkg,
            appName = appName,
            titleSummary = safeTitle,
            postedAtMs = postedAtMs
        )''',
'''        val safeTitle = rawTitle!!
            .trim()
            .replace(standaloneDigitSequence, "••••")
            .take(60)
        val safeMessagePreview = rawBody.orEmpty()
            .trim()
            .replace(standaloneDigitSequence, "••••")
            .take(160)

        return NotificationSummaryUi(
            key = key,
            packageName = cleanPkg,
            appName = appName,
            titleSummary = safeTitle,
            postedAtMs = postedAtMs,
            messagePreview = safeMessagePreview
        )''')

patch("app/src/main/java/com/chitti/assistant/ui/AssistantViewModel.kt",
'''                            "\${it.appName}: \${it.titleSummary}"''',
'''                            "\${it.appName}: \${it.titleSummary}" +
                                if (it.messagePreview.isNotBlank()) " — \${it.messagePreview}" else ""''')

patch("app/src/main/java/com/chitti/assistant/ui/screens/VoiceAssistantScreen.kt",
'''                                    Text(notif.titleSummary, style = MaterialTheme.typography.bodySmall)''',
'''                                    Text(notif.titleSummary, style = MaterialTheme.typography.bodySmall)
                                    if (notif.messagePreview.isNotBlank()) {
                                        Text(
                                            notif.messagePreview,
                                            style = MaterialTheme.typography.bodySmall,
                                            maxLines = 2,
                                            color = MaterialTheme.colorScheme.onSurfaceVariant
                                        )
                                    }''')

patch("app/src/test/java/com/chitti/assistant/monitoring/AppUsageAndNotificationFilterTest.kt",
'''        assertNotNull(safe)
        assertTrue(safe!!.titleSummary.contains("Ravi"))''',
'''        assertNotNull(safe)
        assertTrue(safe!!.titleSummary.contains("Ravi"))
        assertTrue(safe.messagePreview.contains("Team standup"))''')
