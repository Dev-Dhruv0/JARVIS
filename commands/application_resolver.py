from pathlib import Path
import os
import shutil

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

    return [directories for directory in directories if directory.exists()]

def find_in_path(application_name):
    """Try to find an application executable through Windows PATH."""

    executable = shutil.which(application_name)

    if executable:
        return Path(executable)

    return None

def discover_applications():
    """Discover applications registered through the Windows Start Menu."""

    applications = {}

    for start_menu in get_start_menu_directories():
        for shortcut in start_menu.rglob("*.lnk"):
            name = shortcut.stem.lower().strip()

            if name:
                applications[name] = shortcut

    return applications

if __name__ == "__main__":
    applications = discover_applications()

    print(f"Discovered {len(applications)} applications.")

    for name in sorted(applications)[:30]:
        print(name)