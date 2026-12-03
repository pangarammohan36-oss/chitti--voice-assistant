# CHITTI AI — Project Structure

```text
CHITTI-COMPLETE-ANDROID-PROJECT/
├── settings.gradle.kts                  # Gradle root ("CHITTI") & :app module include
├── build.gradle.kts                     # AGP 8.9.1, Kotlin 2.0.20, Compose Compiler 2.0.20
├── gradle.properties                    # AndroidX, non-transitive R class, JVM args
├── gradlew                              # Unix Gradle wrapper script (mode 0755)
├── gradlew.bat                          # Windows Gradle wrapper script
├── gradle/wrapper/
│   ├── gradle-wrapper.jar               # Bootstraps Gradle without local install
│   └── gradle-wrapper.properties        # Pins gradle-8.11.1-bin.zip
├── .github/workflows/android.yml        # CI: JDK 17 + API 36 SDK + tests + lint + APK
├── README.md                            # Root project overview & build quickstart
├── docs/                                # Complete audit, privacy, permissions & guides
└── app/
    ├── build.gradle.kts                 # com.chitti.assistant, compileSdk 36, targetSdk 36, minSdk 26
    ├── proguard-rules.pro               # Release log stripping & R8 optimization
    └── src/
        ├── main/
        │   ├── AndroidManifest.xml      # Least-privilege permissions, services, backup opt-out
        │   ├── assets/
        │   │   └── chitti_architecture_manifest.json
        │   ├── res/                     # Material 3 themes, English & Telugu strings, XML security configs
        │   └── java/com/chitti/assistant/
        │       ├── ChittiApp.kt
        │       ├── MainActivity.kt      # ActivityResult pickers, runtime permissions, lifecycle wipe
        │       ├── AssistantScreen.kt
        │       ├── accessibility/       # ChittiAccessibilityService (pre-scan banking shield)
        │       ├── background/          # HealthScheduler, HealthWorker, BootRecoveryReceiver
        │       ├── core/
        │       │   ├── CommandRouter.kt # Central local deterministic command router + anti-override
        │       │   ├── ai/              # ExternalAiProvider interface & ExternalAiProposalValidator
        │       │   ├── model/           # AssistantUiState, VoicePersona, ProfileRole, Diagnostic models
        │       │   ├── network/         # ConnectivityObserver, OnlineInfoProvider (ExternalAiProvider impl)
        │       │   ├── privacy/         # PrivacyFirewall, KeystoreCryptoBox, NonSensitivePreferences, SafeLogger
        │       │   └── safety/          # SafetyManager, ScamGuard, AppSignatureVerifier
        │       ├── execution/           # AppDiscoveryManager, ContactsBridge, DeviceController, DeviceDiagnostics,
        │       │                        # MediaPrivacyManager, MessagingDispatcher, SmsInboxReader
        │       ├── monitoring/          # BatteryMonitor, ThermalMonitor, StorageMonitor, NetworkMonitor,
        │       │                        # AppUsageMonitor, DeviceHealthMonitor
        │       ├── nlu/                 # IntentUnderstandingEngine, ResponseEngine, LocalAssistantResponder
        │       ├── notifications/       # ChittiNotificationListenerService (allowlist + OTP/bank filter)
        │       ├── privacy/             # PermissionManager, PrivacyController
        │       ├── profiles/            # ProfileManager (Owner/Family/Guest, PBKDF2 PINs, BiometricGate)
        │       ├── ui/                  # AssistantViewModel, components/, screens/, theme/
        │       └── voice/               # SpeechManager, SpeechPrivacyPolicy, TTSManager, WakeWordForegroundService
        ├── test/java/com/chitti/assistant/   # 11 JUnit4 unit test suites
        └── androidTest/java/com/chitti/assistant/ # Compose UI instrumentation test
```
