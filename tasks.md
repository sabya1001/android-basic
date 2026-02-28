# Project Tasks

Follow these step-by-step tasks to complete your local setup and testing:

- [ ] **Task 1:** Install PostgreSQL & Configure `database.py`.
- [ ] **Task 2:** Setup Python Venv and install `requirements.txt`.
- [ ] **Task 3:** Start the server using `uvicorn main:app --reload`.
- [ ] **Task 4:** Test Backend locally using `http://localhost:8000/docs` in your browser.
    *   Create a user with your chosen role.
    *   Test user login and fetching the Token.
- [ ] **Task 5:** Open Android Studio and create an Empty Compose Activity.
- [ ] **Task 6:** Copy the provided Kotlin files into `com.example.marketplace`.
- [ ] **Task 7:** Allow Cleartext Traffic targeting `10.0.2.2:8000` inside your Android Manifest.
- [ ] **Task 8:** Bind the ViewModel data to simple Jetpack Compose Views (e.g. `LazyColumn` for products).
- [ ] **Task 9:** Verify connection from Android Emulator to Windows Localhost. Debug any network drops using Logcat.
- [ ] **Task 10:** Wrap up and prepare for Production (Switch to HTTPS, use Room Database for offline caching, switch to environment `.env` variables instead of hardcoded strings).
