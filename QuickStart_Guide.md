# MarketPlace POC - QuickStart Guide

## Prerequisites
1. **Python 3.9+** installed
2. **Android Studio** installed

---

## 🚀 1. Setup Backend (Windows)

We are using SQLite for the POC, so there is no need to configure an external database! Everything is fully self-contained.

Open PowerShell and run these steps sequentially:

1. **Navigate to the backend folder:**
   ```powershell
   cd g:\Sabhya_Android_POC\backend
   ```
2. **Activate Virtual Environment:**
   *(Note: The environment and dependencies are already installed if you ran the tasks!)*
   ```powershell
   .\venv\Scripts\Activate.ps1
   ```
3. **Start FastAPI server:**
   ```powershell
   uvicorn main:app --reload
   ```
   *Your server is now actively running and listening for the Android App!*

4. **Test the API in your browser:**
   Open: [http://localhost:8000/docs](http://localhost:8000/docs)
   You can visually interact with the endpoints right from this webpage!

---

## 📱 2. Setup Android

1. **Create Android Studio Project:**
   Open Android Studio and click **New Project** -> **Empty Activity** (Make sure it uses Jetpack Compose).
   Name the project `Marketplace` and set the package name to `com.example.marketplace`.
2. **Import Code:**
   Go to your `g:\Sabhya_Android_POC\android\app\src\main\java\com\example\marketplace\` folder.
   Copy all the folders (`models`, `network`, `repository`, `ui`) and the `MainActivity.kt` file. Paste them directly into your new Android Studio project's `java/com/example/marketplace` folder.
3. **Add Dependencies:**
   In your app-level `build.gradle.kts` file, add these dependencies inside the `dependencies { ... }` block:
   ```kotlin
   implementation("com.squareup.retrofit2:retrofit:2.9.0")
   implementation("com.squareup.retrofit2:converter-gson:2.9.0")
   implementation("androidx.lifecycle:lifecycle-viewmodel-compose:2.6.1")
   ```
   Click **Sync Now** in the top right corner.
4. **Enable Network Traffic:**
   Open your AndroidManifest.xml (located in `app/src/main/`).
   Add the INTERNET permission **above** the `<application>` tag:
   ```xml
   <uses-permission android:name="android.permission.INTERNET" />
   ```
   Add Cleartext traffic **inside** the `<application>` tag:
   ```xml
   android:usesCleartextTraffic="true"
   ```
5. **Run Emulator:**
   Start the Android Emulator! The app will automatically connect to `http://10.0.2.2:8000` (which is your Windows localhost) and fetch the products from your Python backend!
