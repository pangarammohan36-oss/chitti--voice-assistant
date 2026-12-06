# Building and Installing CHITTI APK Using Only Your Android Phone

**Important Honesty Note:** This AI Studio sandbox runs on Node.js + Python only and does **not** have Java JDK, Gradle, or the Android SDK installed, so a signed/debug `.apk` binary cannot be compiled directly inside this workspace. Instead, this repository includes a pre-configured **GitHub Actions workflow** (`.github/workflows/android.yml`) that compiles the real `app-debug.apk` on GitHub's Linux runners for free using only your phone's browser.

## Step 1: Create a Free GitHub Repository on Your Phone
1. Open **Chrome** on your Android phone and go to `https://github.com` (sign in or create a free account).
2. Tap **+** (top right) -> **New repository**.
3. Name it `chitti-android`, choose **Public** or **Private** (both include free GitHub Actions minutes), and tap **Create repository**.

## Step 2: Upload the Extracted Project Files to GitHub
1. Download `CHITTI-COMPLETE-ANDROID-PROJECT.zip` from the CHITTI web panel onto your phone's **Downloads** folder.
2. Open the Android **Files** app -> **Downloads** -> tap `CHITTI-COMPLETE-ANDROID-PROJECT.zip` -> **Extract**.
3. Ensure these files sit at the **root** of your GitHub repository (not inside an extra subfolder):
   - `.github/workflows/android.yml`
   - `README.md`
   - `.gitignore`
   - `gradlew`
   - `gradlew.bat`
   - `settings.gradle.kts`
   - `build.gradle.kts`
   - `gradle.properties`
   - `gradle/wrapper/gradle-wrapper.jar`
   - `gradle/wrapper/gradle-wrapper.properties`
   - `app/build.gradle.kts`
   - `app/...`
4. On GitHub in Chrome, tap **uploading an existing file** (or use **Termux** + `git push` if you have lots of nested folders).

## Step 3: Run the Build on GitHub Actions
1. In your GitHub repository on Chrome, tap the **Actions** tab.
2. If prompted, tap **I understand my workflows, go ahead and enable them**.
3. Select **CHITTI Android Debug Build**.
4. Tap **Run workflow** -> **Run workflow** (if it did not start automatically).
5. Wait 2–4 minutes for `build-and-test` to complete:
   - **Green checkmark:** `testDebugUnitTest`, `lintDebug`, and `assembleDebug` all passed!
   - **Red X:** Tap the failed step, copy the error text, and paste it back into our chat so I can fix the exact error.

## Step 4: Download & Install `app-debug.apk`
1. Tap the green workflow run -> scroll down to **Artifacts**.
2. Tap **`chitti-debug-apk`** to download `chitti-debug-apk.zip`.
3. Open Android **Files** -> **Downloads** -> tap `chitti-debug-apk.zip` -> **Extract**.
4. Tap `app-debug.apk` to install.
5. If Android prompts *"For your security, your phone currently isn't allowed to install unknown apps from this source"*, tap **Settings** -> toggle **Allow from this source** -> go back and tap **Install**.

## Step 5: What to Verify on Your Phone
1. **Orb & Speech:** Verify **Strict Privacy** is ON by default; tap the glowing orb, grant Microphone, and test `"Time"` / `"Battery check"` / `"STOP"`.
2. **Dynamic Apps Tab:** Verify all launchable installed apps appear automatically; test `"WhatsApp open chey"` or `"Open Camera"`.
3. **Scrolling & Problem Mode (Optional Accessibility):** Enable **CHITTI Visible Assistant Control** in Android Accessibility Settings (on Android 13+ sideloads, first tap **App Info -> ⋮ -> Allow restricted settings**), then test `"Scroll down"`, `"Back ki vellu"`, and `"Show me the problem"`.
4. **Wake-Word (Optional):** Toggle `"Hey Chitti"` in the Privacy tab (requires Android 12+ on-device speech recognition).
