
import os
import sys
import shutil
import subprocess
import threading
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

if getattr(sys, "frozen", False):
    BASE_DIR = os.path.dirname(sys.executable)
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

SOURCE_EXE = os.path.join(BASE_DIR, "batchrc.exe")

APP_NAME = "BatchRC"
VERSION = "2.0"
START_MENU = os.path.join(
    os.environ.get("PROGRAMDATA", r"C:\ProgramData"),
    "Microsoft",
    "Windows",
    "Start Menu",
    "Programs"
)

SOURCE_EXE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "batchrc.exe"
)


class BatchRCSetup(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("BatchRC Setup 2.0")
        self.geometry("620x440")
        self.resizable(False, False)

        self.install_root = tk.StringVar(
            value=r"C:\Programs\Batchrc"
        )

        self.create_shortcut = tk.BooleanVar(value=True)

        self.build_ui()

    def build_ui(self):
        main = ttk.Frame(self, padding=18)
        main.pack(fill="both", expand=True)

        ttk.Label(
            main,
            text="BATCHRC™ SETUP",
            font=("Segoe UI", 20, "bold")
        ).pack(anchor="w")

        ttk.Label(
            main,
            text="Version 2.0 | Windows Installer"
        ).pack(anchor="w", pady=(0, 15))

        ttk.Label(
            main,
            text="Installation drive / root:"
        ).pack(anchor="w")

        path_frame = ttk.Frame(main)
        path_frame.pack(fill="x", pady=5)

        ttk.Entry(
            path_frame,
            textvariable=self.install_root
        ).pack(side="left", fill="x", expand=True)

        ttk.Button(
            path_frame,
            text="Browse",
            command=self.browse
        ).pack(side="left", padx=5)

        ttk.Checkbutton(
            main,
            text="Create Start Menu shortcut",
            variable=self.create_shortcut
        ).pack(anchor="w", pady=8)

        self.preview = ttk.Label(
            main,
            text="",
            foreground="green"
        )
        self.preview.pack(anchor="w", pady=5)

        self.install_root.trace_add(
            "write",
            lambda *_: self.update_preview()
        )

        ttk.Label(main, text="Installer log:").pack(anchor="w")

        self.log = tk.Text(
            main,
            height=10,
            font=("Consolas", 9),
            state="disabled"
        )
        self.log.pack(fill="both", expand=True, pady=5)

        buttons = ttk.Frame(main)
        buttons.pack(fill="x", pady=5)

        self.install_button = ttk.Button(
            buttons,
            text="Install BatchRC",
            command=self.start_install
        )
        self.install_button.pack(side="right")

        ttk.Button(
            buttons,
            text="Exit",
            command=self.destroy
        ).pack(side="right", padx=8)

        self.update_preview()

    def browse(self):
        drive = filedialog.askdirectory(
            title="Select installation drive"
        )

        if drive:
            self.install_root.set(
                os.path.join(drive, "Programs", "Batchrc")
            )

    def update_preview(self):
        root = self.install_root.get().strip()

        self.preview.config(
            text=f"App path: {os.path.join(root, 'version-2.0')}"
        )

    def log_message(self, message):
        self.log.config(state="normal")
        self.log.insert("end", message + "\n")
        self.log.see("end")
        self.log.config(state="disabled")

    def start_install(self):
        if not os.path.isfile(SOURCE_EXE):
            messagebox.showerror(
                "Missing file",
                "Không tìm thấy batchrc.exe!\n\n"
                f"Đường dẫn cần có:\n{SOURCE_EXE}"
            )
            return

        root = os.path.abspath(
            os.path.expandvars(self.install_root.get().strip())
        )

        if not root:
            messagebox.showerror(
                "Invalid path",
                "Vui lòng chọn thư mục cài đặt."
            )
            return

        target_dir = os.path.join(root, "version-2.0")
        target_exe = os.path.join(target_dir, "batchrc.exe")

        if os.path.exists(target_exe):
            if not messagebox.askyesno(
                "Already installed",
                "BatchRC đã tồn tại. Ghi đè?"
            ):
                return

        self.install_button.config(state="disabled")

        threading.Thread(
            target=self.install_worker,
            args=(root,),
            daemon=True
        ).start()

    def install_worker(self, root):
        try:
            version_dir = os.path.join(root, "version-2.0")
            target_exe = os.path.join(version_dir, "batchrc.exe")

            os.makedirs(version_dir, exist_ok=True)

            self.after(
                0,
                self.log_message,
                f"Created: {version_dir}"
            )

            shutil.copy2(SOURCE_EXE, target_exe)

            self.after(
                0,
                self.log_message,
                f"Copied: {target_exe}"
            )

            # Tạo uninstaller
            uninstaller = os.path.join(root, "uninst00.bat")

            uninstall_code = r"""@echo off
title BatchRC Uninstaller
echo BatchRC 2.0 Uninstaller
echo.
echo Install directory:
echo "%~dp0"
echo.
choice /C YN /M "Uninstall BatchRC?"
if errorlevel 2 exit /b

set "ROOT=%~dp0"
set "SHORTCUT=%ProgramData%\Microsoft\Windows\Start Menu\Programs\Batchrc.lnk"

if exist "%SHORTCUT%" del /f /q "%SHORTCUT%"

if exist "%ROOT%version-2.0" (
    rmdir /s /q "%ROOT%version-2.0"
)

del /f /q "%ROOT%uninst00.bat"

echo.
echo BatchRC has been uninstalled.
pause
"""

            with open(
                uninstaller,
                "w",
                encoding="utf-8"
            ) as file:
                file.write(uninstall_code)

            self.after(
                0,
                self.log_message,
                f"Created: {uninstaller}"
            )

            # Tạo shortcut Start Menu
            if self.create_shortcut.get():
                shortcut_path = os.path.join(
                    START_MENU,
                    "Batchrc.lnk"
                )

                os.makedirs(START_MENU, exist_ok=True)

                ps_script = f"""
$ws = New-Object -ComObject WScript.Shell
$s = $ws.CreateShortcut('{shortcut_path}')
$s.TargetPath = '{target_exe}'
$s.WorkingDirectory = '{version_dir}'
$s.Description = 'BatchRC Shell'
$s.Save()
"""

                subprocess.run(
                    [
                        "powershell.exe",
                        "-NoProfile",
                        "-ExecutionPolicy",
                        "Bypass",
                        "-Command",
                        ps_script
                    ],
                    check=True,
                    capture_output=True,
                    text=True
                )

                self.after(
                    0,
                    self.log_message,
                    f"Shortcut: {shortcut_path}"
                )

            self.after(
                0,
                messagebox.showinfo,
                "Installation Complete",
                "BatchRC 2.0 installed successfully!\n\n"
                f"App:\n{target_exe}\n\n"
                f"Uninstaller:\n{uninstaller}"
            )

        except Exception as error:
            self.after(
                0,
                messagebox.showerror,
                "Installation Error",
                str(error)
            )

            self.after(
                0,
                self.log_message,
                f"ERROR: {error}"
            )

        finally:
            self.after(
                0,
                self.install_button.config,
                {"state": "normal"}
            )


if __name__ == "__main__":
    app = BatchRCSetup()
    app.mainloop()
