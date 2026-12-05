# BATCHRC™

### BATCHRC™ — Windows Command Shell

[![Version](https://img.shields.io/badge/version-2.0-blue.svg)](https://github.com/)
[![Platform](https://img.shields.io/badge/platform-Windows-0078D4.svg)](https://www.microsoft.com/windows)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Language](https://img.shields.io/badge/language-Python-yellow.svg)](https://www.python.org/)

**BATCHRC™** is a lightweight command shell for Windows, developed by **DungVN21488**.

BATCHRC provides a simple command-line environment by utilizing existing Windows system capabilities.

---

## ✨ Features

- Lightweight Windows command shell
- Command-line interface
- Windows command execution
- Custom console interface
- Python-based shell engine
- Standalone executable (`batchrc.exe`)
- GUI installer
- Custom installation directory
- Start Menu shortcut support
- Batch uninstaller
- Windows-only application

---

## 📥 Installation

### Windows Installation

1. Download `BATCHRC.zip` from the Releases page.
2. Extract the downloaded ZIP archive.
3. Open the extracted `BATCHRC` folder.
4. Double-click `BatchRCSetup.exe`.
5. Choose your installation directory.
6. Click **Install BatchRC**.
7. Launch BATCHRC from the Windows Start Menu.

### Download Package Structure

The downloaded ZIP archive contains:

```text
BATCHRC/
├── BatchRCSetup.exe
└── batchrc.exe
```

**Important:** `batchrc.exe` must remain in the same directory as `BatchRCSetup.exe` before installation.

### Default Installation Location

```text
C:\Programs\Batchrc\
├── version-2.0\
│   └── batchrc.exe
└── uninst00.bat
```

### Start Menu

The installer creates the following shortcut:

```text
C:\ProgramData\Microsoft\Windows\Start Menu\Programs\
└── Batchrc.lnk
```

### Uninstallation

To uninstall BATCHRC:

1. Navigate to the installation directory.
2. Run `uninst00.bat`.
3. Confirm the uninstallation.

---

## 🖥️ System Requirements

- Microsoft Windows
- Windows-compatible executable environment

---

## 🛠️ Development

BATCHRC is developed using Python.

### Source Structure

```text
BATCHRC/
├── batchrc.py
├── ConsoleEngine.py
├── batchrcsetup.py
├── LICENSE
└── README.md
```

### Build BATCHRC

Build the main shell executable using PyInstaller:

```powershell
PyInstaller --onefile --clean --noconfirm --name BATCHRC --specpath "%TEMP%" --workpath "%TEMP%\BATCHRC-build" --distpath . batchrc.py
```

### Build GUI Installer

```powershell
PyInstaller --onefile --clean --noconfirm --noconsole --name BatchRCSetup --specpath "%TEMP%" --workpath "%TEMP%\BatchRCSetup-build" --distpath . batchrcsetup.py
```

### Build Release ZIP

Release package:

```text
BATCHRC/
├── BatchRCSetup.exe
└── batchrc.exe
```

Compress the folder into `BATCHRC.zip` for distribution.

---

## 📄 License

BATCHRC is licensed under the **MIT License**.

See the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

**DungVN21488**

Copyright © 2026 DungVN21488.

---

## 💻 Platform

BATCHRC is designed for Windows.

**BATCHRC™ — A Windows Shell Project.**
