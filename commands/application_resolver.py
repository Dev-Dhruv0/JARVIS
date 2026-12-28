from pathlib import Path
import os
import shutil
import winreg
import subprocess
import json

from commands.application_target import ApplicationTarget


def get_start_menu_directories():
    """Return Windows Start Menu directories used for application discovery."""

    directories = []

    program_data = os.environ.get("ProgramData")
    app_data = os.environ.get("APPDATA")

    if program_data:
        directories.append(
            Path(program_data) / "Microsoft" / "Windows" / "Start Menu"
        )

    if app_data:
        directories.append(
            Path(app_data) / "Microsoft" / "Windows" / "Start Menu"
        )

    return [directory for directory in directories if directory.exists()]


def discover_start_menu_applications():
    """Discover applications from Windows Start Menu shortcuts."""

    applications = {}

    for start_menu in get_start_menu_directories():
        for shortcut in start_menu.rglob("*.lnk"):
            name = shortcut.stem.lower().strip()

            if name:
                applications[name] = shortcut

    return applications


def discover_packaged_applications():
    """Discover Windows packaged applications through StartApps."""

    applications = {}

    try:
        result = subprocess.run(
            [
                "powershell.exe",
                "-NoProfile",
                "-Command",
                "Get-StartApps | "
                "Select-Object Name, AppID | "
                "ConvertTo-Json -Compress",
            ],
            capture_output=True,
            text=True,
            check=True,
        )

    except (subprocess.CalledProcessError, OSError):
        return applications

    if not result.stdout.strip():
        return applications

    try:
        data = json.loads(result.stdout)

    except json.JSONDecodeError:
        return applications

    if isinstance(data, dict):
        data = [data]

    for application in data:
        name = application.get("Name")
        app_id = application.get("AppID")

        if not name or not app_id:
            continue

        applications.setdefault(
            name.lower().strip(),
            ApplicationTarget(
                target_type="packaged",
                target=app_id,
            ),
        )

    return applications


def find_in_path(application_name):
    """Try to find an application executable through Windows PATH."""

    executable = shutil.which(application_name)

    if executable:
        return Path(executable)

    return None


def discover_path_applications():
    """Discover executable applications available through Windows PATH."""

    applications = {}

    path_value = os.environ.get("PATH", "")

    for directory in path_value.split(os.pathsep):
        if not directory:
            continue

        directory = Path(directory)

        if not directory.exists():
            continue

        try:
            for executable in directory.iterdir():
                if not executable.is_file():
                    continue

                if executable.suffix.lower() != ".exe":
                    continue

                name = executable.stem.lower().strip()

                if name:
                    applications.setdefault(name, executable)

        except (PermissionError, OSError):
            continue

    return applications


def get_registry_app_paths():
    """Return Windows Registry locations used for applications discovery."""

    return [
        (
            winreg.HKEY_LOCAL_MACHINE,
            r"SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths",
        ),
        (
            winreg.HKEY_LOCAL_MACHINE,
            r"SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\App Paths",
        ),
        (
            winreg.HKEY_CURRENT_USER,
            r"SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths",
        ),
    ]


def discover_registry_applications():
    """Discover applications registered through Windows App Paths."""

    applications = {}

    for hive, registry_path in get_registry_app_paths():
        try:
            with winreg.OpenKey(hive, registry_path) as root:
                index = 0

                while True:
                    try:
                        subkey_name = winreg.EnumKey(root, index)
                        index += 1

                    except OSError:
                        break

                    try:
                        with winreg.OpenKey(root, subkey_name) as app_key:
                            executable, _ = winreg.QueryValueEx(
                                app_key,
                                None,
                            )

                            if not executable:
                                continue

                            executable = Path(executable.strip('"'))

                            if not executable.exists():
                                continue

                            name = Path(subkey_name).stem.lower().strip()

                            if name:
                                applications.setdefault(
                                    name,
                                    executable,
                                )

                    except (FileNotFoundError, PermissionError, OSError):
                        continue

        except (FileNotFoundError, PermissionError, OSError):
            continue

    return applications


def get_windows_system_directories():
    """Return Windows directories containing system executables."""

    directories = []

    windows_directory = os.environ.get("WINDIR")

    if windows_directory:
        windows_directory = Path(windows_directory)

        directories.extend(
            [
                windows_directory / "System32",
                windows_directory,
            ]
        )

    return [
        directory
        for directory in directories
        if directory.exists()
    ]


def discover_system_applications():
    """Discover executable applications from Windows system directories."""

    applications = {}

    for directory in get_windows_system_directories():
        try:
            for executable in directory.glob("*.exe"):
                if not executable.is_file():
                    continue

                name = executable.stem.lower().strip()

                if name:
                    applications.setdefault(
                        name,
                        executable,
                    )

        except (PermissionError, OSError):
            continue

    return applications


def resolve_shortcut(shortcut):
    """Resolve a Windows .lnk shortcut to its actual launch target."""

    import win32com.client

    shell = win32com.client.Dispatch("WScript.Shell")
    shortcut = shell.CreateShortcut(str(shortcut))

    target = shortcut.Targetpath
    arguments = shortcut.Arguments
    working_directory = shortcut.WorkingDirectory

    return {
        "target": Path(target) if target else None,
        "arguments": arguments,
        "working_directory": (
            Path(working_directory) if working_directory else None
        ),
    }


def discover_applications():
    """
    Discover applications from all currently supported Windows sources.

    Packaged applications are given priority when their names overlap
    with Start Menu shortcuts because they provide a native AppID target.
    """

    applications = {}

    # 1. Windows packaged applications
    for name, target in discover_packaged_applications().items():
        applications.setdefault(name, target)

    # 2. Start Menu applications
    for name, shortcut in discover_start_menu_applications().items():
        applications.setdefault(name, shortcut)

    # 3. Windows PATH applications
    for name, executable in discover_path_applications().items():
        applications.setdefault(name, executable)

    # 4. Registry App Paths
    for name, executable in discover_registry_applications().items():
        applications.setdefault(name, executable)

    # 5. Windows system executables
    for name, executable in discover_system_applications().items():
        applications.setdefault(name, executable)

    return applications


if __name__ == "__main__":
    applications = discover_applications()

    print(
        f"Discovered {len(applications)} applications.\n"
    )

    for name in sorted(applications)[:50]:
        print(f"{name} -> {applications[name]}")
