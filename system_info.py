# system_info.py

# Load Python's tools for reading system information
import json
import os
import platform
import socket
import subprocess



# Get the name of the computer running the app
def get_computer_name() -> str:
    return socket.gethostname()


# Detect the operating system on the computer running the app
def get_os_version() -> str:
    system = platform.system()

    # Windows: show the release and build number
    if system == "Windows":
        release, version, _, _ = platform.win32_ver()
        return f"Windows {release} ({version})"

    # macOS: Python reports "Darwin", so display the familiar name
    if system == "Darwin":
        version = platform.mac_ver()[0]
        return f"macOS {version}"

    # Linux: show the distribution name and version when available
    if system == "Linux":
        try:
            return platform.freedesktop_os_release().get("PRETTY_NAME") or "Linux"
        except OSError:
            return "Linux"

    # Fall back to the name Python detected
    return system or "Unknown"

# Read the number of logical processors reported by the operating system
def get_logical_cpu_count() -> int | None:
    return os.cpu_count()

# Read the CPU model reported by Windows
def get_cpu_model() -> str:
    if platform.system() != "Windows":
        return "Unavailable on this OS"

    # Load the Windows registry module only when running on Windows
    import winreg

    key_path = r"HARDWARE\DESCRIPTION\System\CentralProcessor\0"
    try:
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, key_path) as key:
            model, _ = winreg.QueryValueEx(key, "ProcessorNameString")
            return model.strip() or "Unknown"
    except OSError:
        return "Unknown"

# Read the display adapter names and installed driver versions on Windows
def get_display_adapters() -> list[dict]:
    if platform.system() != "Windows":
        return []

    # Return a JSON list even when Windows finds only one adapter
    command = (
        "$ErrorActionPreference = 'Stop'; "
        "[Console]::OutputEncoding = [System.Text.Encoding]::UTF8; "
        "$adapters = @(Get-CimInstance -ClassName Win32_VideoController | "
        "Select-Object Name, DriverVersion); "
        "ConvertTo-Json -InputObject $adapters -Compress"
    )

    result = subprocess.run(
        ["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", command],
        capture_output=True,
        encoding="utf-8-sig",
        check=True,
        timeout=15,
    )

    # Turn PowerShell's JSON output into a Python list
    return json.loads(result.stdout)


    