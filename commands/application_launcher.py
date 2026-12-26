import os
import subprocess
from pathlib import Path

def launch_application(target, arguments="", working_directory=None):
    """Launch an executable or Windows shortcut."""

    target = Path(target)

    if not target.exists():
        return False, f"The application executable was not found: {target}"

    try:
        if target.suffix.lower() in {".lnk", ".url"}:
            os.startfile(str(target))
        else:
            command = [str(target)]

            if arguments:
                command.extend(arguments.split())
            
            subprocess.Popen(
                command,
                cwd=(
                    str(working_directory)
                    if working_directory
                    else None
                ),
            )
        return True, f"Launching {target.stem}."
    
    except Exception as error:
        print(f"Application launch error: {error}")
        return False, f"I couldn't launch {target.stem}."


if __name__=="__main__":
    from application_resolver import discover_applications, resolve_shortcut

    applications = discover_applications()

    chrome = next(
        (
            shortcut
            for name, shortcut in applications.items()
            if "chrome" in name
        ),
        None
    )

    if not chrome:
        print("Chrome was not discovered.")
    else:
        resolved = resolve_shortcut(chrome)
        
        if resolved["target"]:
            success, message = launch_application(
                resolved["target"],
                resolved["arguments"],
                resolved["working_directory"],
            )
        else:
            success, message = launch_application(chrome)

        print(message)