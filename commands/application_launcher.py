import os
import subprocess
from pathlib import Path

from commands.application_target import ApplicationTarget


def launch_application(target, arguments="", working_directory=None):
    """Launch an application target on Windows."""

    if isinstance(target, ApplicationTarget):
        return _launch_target(target)

    return _launch_path(
        target,
        arguments=arguments,
        working_directory=working_directory,
    )


def _launch_target(target):
    """Launch an application represented by an ApplicationTarget."""

    if target.target_type == "packaged":
        return _launch_packaged_application(target)

    if target.target_type in {"executable", "shortcut"}:
        return _launch_path(
            target.target,
            arguments=target.arguments,
            working_directory=target.working_directory,
        )

    return (
        False,
        f"I don't know how to launch target type '{target.target_type}'.",
    )


def _launch_packaged_application(target):
    """Launch a Windows packaged application using its AppID."""

    app_id = str(target.target)

    if not app_id:
        return False, "The packaged application has no AppID."

    try:
        os.startfile(f"shell:AppsFolder\\{app_id}")
        return True, f"Launching {app_id.split('!')[0]}."

    except OSError as error:
        print(f"Packaged application launch error: {error}")
        return False, "I couldn't launch the packaged application."


def _launch_path(target, arguments="", working_directory=None):
    """Launch an executable or Windows shortcut path."""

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


if __name__ == "__main__":
    from commands.application_resolver import discover_applications, resolve_shortcut

    applications = discover_applications()

    chrome = next(
        (
            shortcut
            for name, shortcut in applications.items()
            if "chrome" in name
        ),
        None,
    )

    if not chrome:
        print("Chrome was not discovered.")
    else:
        if isinstance(chrome, ApplicationTarget):
            success, message = launch_application(chrome)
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
