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
    """Find the best matching application from discovered applications."""

    target = normalize_name(application)
    target_words = set(target.split())

    if not target_words:
        return None, None

    # 1. Exact application name.
    for name, executable in applications.items():
        if normalize_name(name) == target:
            return executable, None

    # 2. Prefer candidates whose complete name is represented by the
    #    requested phrase. This handles requests such as "open Store"
    #    without allowing an unrelated shared word to win.
    contained_matches = []

    for name, executable in applications.items():
        normalized_name = normalize_name(name)
        application_words = set(normalized_name.split())

        if application_words.issubset(target_words):
            contained_matches.append(
                (
                    name,
                    executable,
                    len(application_words),
                )
            )

    if contained_matches:
        contained_matches.sort(
            key=lambda match: match[2],
            reverse=True,
        )

        best_score = contained_matches[0][2]
        best_matches = [
            match
            for match in contained_matches
            if match[2] == best_score
        ]

        if len(best_matches) == 1:
            return best_matches[0][1], None

    # 3. Prefer candidates containing every requested word.
    complete_matches = []

    for name, executable in applications.items():
        normalized_name = normalize_name(name)
        application_words = set(normalized_name.split())

        if target_words.issubset(application_words):
            complete_matches.append(
                (
                    name,
                    executable,
                    len(application_words),
                )
            )

    if complete_matches:
        complete_matches.sort(
            key=lambda match: match[2],
        )

        best_score = complete_matches[0][2]
        best_matches = [
            match
            for match in complete_matches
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
            f"I found multiple applications matching {application}: {names}.",
        )

    # 4. Fall back to shared-word matching, but score candidates by how
    #    much of their own name matched. This prevents a generic shared
    #    word such as "microsoft" from creating false ambiguity.
    matches = []

    for name, executable in applications.items():
        normalized_name = normalize_name(name)
        application_words = set(normalized_name.split())
        shared_words = target_words & application_words

        if shared_words:
            matches.append(
                (
                    name,
                    executable,
                    len(shared_words),
                    len(application_words),
                )
            )

    if matches:
        matches.sort(
            key=lambda match: (
                match[2],
                match[2] / match[3],
            ),
            reverse=True,
        )

        best_score = (
            matches[0][2],
            matches[0][2] / matches[0][3],
        )

        best_matches = [
            match
            for match in matches
            if (
                match[2],
                match[2] / match[3],
            ) == best_score
        ]

        if len(best_matches) == 1:
            return best_matches[0][1], None

        names = ", ".join(
            match[0].title()
            for match in best_matches[:5]
        )

        return (
            None,
            f"I found multiple applications matching {application}: {names}.",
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
        applications,
    )

    if error:
        return False, error

    if application_path:
        resolved = resolve_application_target(application_path)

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
            f"I couldn't resolve the application {application}.",
        )

    # If the application wasn't found in the discovered applications,
    # try Windows PATH as a fallback.
    executable = find_in_path(application)

    if executable:
        return launch_application(executable)

    return (
        False,
        f"I couldn't find an application matching {application}.",
    )


if __name__ == "__main__":
    success, message = open_application("chrome")
    print(message)
