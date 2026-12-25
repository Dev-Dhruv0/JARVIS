from commands.application_resolver import (
    discover_applications,
    find_in_path,
    resolve_shortcut,
)

from commands.application_launcher import launch_application

def normalize_name(name):
    """Normalize an application name for comparison."""

    return " ".join(name.lower().strip().split())

def find_application(application, applications):
    """Find an application from dynamically discovered applications."""

    target = normalize_name(application)

    # Try an exact match first.
    for name, shortcut in applications.items():
        if normalize_name(name) == target:
            return shortcut, None
        
    # Try a partial match.
    matches = []

    for name, shortcut in applications.items():
        normalized_name = normalize_name(name)

        if target in normalized_name or normalized_name in target:
            matches.append((name, shortcut))

    if len(matches) == 1:
        return matches[0][1], None

    if len(matches) > 1:
        names = ", ".join(name.title() for name, _ in matches[:5])

        return (
            None,
            f"I found multiple applications matching {application}: {names}.",
        )
    return None, None

def open_application(application):
    """Find and launch an application dynamically."""

    application = application.strip()

    if not application:
        return False, "You didn't specify an application."
    
    applications = discover_applications()

    shortcut, error = find_application(
        application,
        applications
    )

    if error:
        return False, error

    if shortcut:
        resolved = resolve_shortcut(shortcut)

        target = resolved["target"]

        if not target:
            return False, f"I couldn't resolve the application {application}."
        
        return launch_application(
            target,
            resolved['arguments'],
            resolved['working_directory'],
        )
    
    # If the application wasn't found in the Start Menu,
    # try Windows PATH as a fallback.
    executable = find_in_path(application)

    if executable:
        return launch_application(executable)
    
    return False, f"I couldn't find an application matching {application}."

if __name__ =="__main__":
    success, message = open_application("chrome")
    print(message)