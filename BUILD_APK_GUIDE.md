# CHITTI AI — Phone-Only APK Build Guide (GitHub Actions)

This AI Studio environment runs Node.js + Python without JDK 17 or the Android SDK, so `.apk` binaries are compiled using the included **GitHub Actions CI workflow** (`.github/workflows/android.yml`) configured for **Android 16 (`compileSdk 36`, `targetSdk 36`)**, **AGP `8.9.1`**, **Gradle `8.11.1`**, **Kotlin `2.0.20`**, and **JDK `17`**.

## Step-by-Step Build Using Only an Android Phone

### 1. Download & Extract the Project ZIP
1. Open the CHITTI Preview app or workspace export and download **`CHITTI-COMPLETE-ANDROID-PROJECT.zip`**.
2. Open Android **Files** -> **Downloads** -> tap `CHITTI-COMPLETE-ANDROID-PROJECT.zip` -> **Extract**.
3. Verify the extracted root contains:
   - `.github/workflows/android.yml`
   - `build.gradle.kts`, `settings.gradle.kts`, `gradle.properties`
   - `gradlew`, `gradlew.bat`, `gradle/wrapper/gradle-wrapper.jar`, `gradle/wrapper/gradle-wrapper.properties`
   - `app/`, `docs/`, `README.md`

### 2. Create a GitHub Repository on Your Phone
1. Open **Chrome** -> go to `https://github.com` and sign in.
2. Tap **+** -> **New repository** -> name it `chitti-android` -> select **Public** or **Private** -> tap **Create repository**.

### 3. Upload Source Files to Repository Root (`main` branch)
1. Upload the extracted files **so `.github/`, `app/`, `gradle/`, `gradlew`, `build.gradle.kts`, and `settings.gradle.kts` sit directly at the root of `main`** (not inside an extra outer folder).
   - *Tip:* On Android, **Termux** + `git push` or a GitHub mobile git client uploads deep nested `app/src/...` folders faster than browser drag-and-drop.

### 4. Trigger & Monitor the Build Workflow
1. Tap the **Actions** tab in your GitHub repository.
2. If prompted, tap **I understand my workflows, go ahead and enable them**.
3. Select **CHITTI Android Debug Build** -> tap **Run workflow** -> **Run workflow**.
4. GitHub Actions (`ubuntu-latest`) will automatically:
   - Install **JDK 17** (`temurin`)
   - Set up **Android SDK** and install `platforms;android-36` + `build-tools;36.0.0`
   - Cache **Gradle 8.11.1** and run `./gradlew testDebugUnitTest`, `./gradlew lintDebug`, and `./gradlew assembleDebug`
   - Verify `app/build/outputs/apk/debug/app-debug.apk` exists and upload `chitti-debug-apk` + `chitti-test-and-lint-reports`.

### 5. Troubleshooting Failures
If any workflow step shows a red **X**:
- Open the failed step logs OR download the `chitti-test-and-lint-reports` artifact (uploaded even on failure via `if: always()`), and share the exact compiler/lint error text so it can be fixed cleanly.
