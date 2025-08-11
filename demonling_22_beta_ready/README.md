# Demonling RPG

## Mobile Build Instructions (Android, with Buildozer)

This guide explains how to package and build the Kivy-based game as a mobile APK for Android using Buildozer.

### Prerequisites

- **Python 3.7 - 3.11** (recommended: Python 3.10)
- **pip** for Python
- **git**
- **Java JDK 8 or 11**
- **Cython**: `pip install cython`
- **Build tools**: On Ubuntu:  
  ```bash
  sudo apt-get update
  sudo apt-get install -y git zip unzip openjdk-11-jdk python3-pip python3-setuptools python3-wheel python3-venv \
    build-essential autoconf automake libtool pkg-config zlib1g-dev libc6-dev libncurses5-dev libstdc++6 \
    libffi-dev libssl-dev libsqlite3-dev libjpeg-dev libfreetype6-dev
  ```
- **Android SDK, NDK, and other dependencies**: Buildozer will automatically download these when building.

### 1. Install Buildozer

```bash
pip install --user buildozer
```
Or, for a local user install:
```bash
python3 -m pip install --user buildozer
```

### 2. Initialize Buildozer Spec (first time only)

If the `buildozer.spec` file does not exist:
```bash
cd demonling_22_beta_ready
buildozer init
```
Or use the provided `buildozer.spec`.

### 3. Configure Dependencies

Edit `buildozer.spec`:

- Set `requirements` to include all dependencies from your `requirements.txt` (e.g., `kivy`, `numpy`, etc.).
- Make sure `source.main = main.py` and `source.dir = .`.
- Ensure `include_dirs = assets,data` to bundle game assets.

### 4. Build the APK

Run:
```bash
buildozer -v android debug
```
Your APK will be generated in the `bin/` directory.

### 5. Install APK on Your Device

Connect your Android device with USB debugging enabled, then run:
```bash
buildozer android deploy run
```
Or manually install the APK from the `bin/` directory.

---

## iOS (Optional/Experimental)

- You need a Mac and Xcode.
- Install buildozer[ios] and the iOS toolchain:
  ```bash
  pip install --user 'buildozer[ios]'
  ```
- See Kivy documentation for more details: https://kivy.org/doc/stable/guide/packaging-ios.html

---

## Troubleshooting

- If you add new dependencies, update the `requirements` line in `buildozer.spec`.
- For detailed logs, use `buildozer -v android debug`.
- For permissions or orientation, customize the appropriate fields in `buildozer.spec`.

---

## References

- [Buildozer documentation](https://buildozer.readthedocs.io/en/latest/)
- [Kivy packaging for mobile](https://kivy.org/doc/stable/guide/packaging.html)