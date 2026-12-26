from pathlib import Path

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
    target_words = set(target.split())

    # 1. Exact match.
    for name, executable in applications.items():
        if normalize_name(name) == target:
            return executable, None
        
    # 2. Direct partial match.
    partial_matches = []

    for name, executable in applications.items():
        normalized_name = normalize_name(name)
        application_words = set(normalized_name.split())

        if target_words.issubset(application_words):
            word_matches.append(
                (name, executable)
            )

    if len(partial_matches) == 1:
        return partial_matches[0][1], None

    if len(partial_matches) > 1:
        names = ", ".join(name.title() for name, _ in partial_matches[:5])

        return (
            None,
            f"I found multiple applications matching {application}: {names}.",
        )
    
    # 3. Word-based matching.
    target_words = set(target.split())

    matches = []

    for name, executable in applications.items():
        normalized_name = normalize_name(name)
        application_words = set(
            normalized_name.split()
        )

        shared_words = (
            target_words & application_words
        )

        if shared_words:
            matches.append(
                (
                    name,
                    executable,
                    len(shared_words),
                )
            )
        
    if matches:
         # Highest number of shared words wins.
        matches.sort(
            key = lambda match: match[2],
              reverse = True,
         )

        best_score = matches[0][2]

        best_matches = [
            match
            for match in matches
            if match[2] == best_score
        ]

        if len(best_matches) == 1:
            return best_matches[0][1], None
            
        names = ", ".join(
            match[0].title()
            for match in best_matches[:5]
        )

        return (
            None,
            f"I found multiple applications matching "
            f"{application}: {names}.",
        )    
    return None, None

def resolve_application_target(application_path):
    """
    Resolve a discovered application into a launchable target.

    Normal shortcuts are resolved to their executable target.
    Special Windows shortcuts that have no executable target are
    preserved so Windows can launch the shortcut directly.
    """

    application_path = Path(application_path)

    if application_path.suffix.lower() in {".lnk", ".url"}:
        resolved = resolve_shortcut(application_path)

        if resolved["target"]:
            return resolved
        
        return {
            "target": None,
            "arguments": "",
            "working_directory": None,
            "shortcut": application_path,
        }

    if application_path.is_file():
        return {
            "target": application_path,
            "arguments": "",
            "working_directory": application_path.parent,
            "shortcut": None,
        }

    return {
        "target": None,
        "arguments": "",
        "working_directory": None,
        "shortcut": None,
    }

def open_application(application):
    """Find and launch an application dynamically."""

    application = application.strip()

    if not application:
        return False, "You didn't specify an application."
    
    applications = discover_applications()

    application_path, error = find_application(
        application,
        applications
    )

    if error:
        return False, error

    if application_path:
        resolved = resolve_application_target(
            application_path
        )

        target = resolved["target"]

        if target:
            return launch_application(
                target,
                resolved["arguments"],
                resolved["working_directory"],
            )
        
        shortcut = resolved.get("shortcut")

        if shortcut:
            return launch_application(
                shortcut,
                working_directory=shortcut.parent,
            )
        
        return (
            False,
            f"I couldn't resolve the application {application}."
        )
    
    # If the application wasn't found in the Start Menu,
    # try Windows PATH as a fallback.
    executable = find_in_path(application)

    if executable:
        return launch_application(executable)
    
    return (
        False, f"I couldn't find an application matching {application}.",
    )

if __name__ =="__main__":
    success, message = open_application("chrome")
    print(message)