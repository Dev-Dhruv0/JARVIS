import subprocess

APPLICATIONS = {
    "chrome": "chrome",
    "notepad": "notepad",
    "calculator": "calc",
}

def open_application(application):
    """Open a supported Windows application."""

    application = application.lower().strip()

    if application not in APPLICATIONS:
        return False, f"I don't know how to open {application} yet."

    try:
        subprocess.Popen(APPLICATIONS[application])
        return True, f"Opening {application}."

    except Exception as error:
        print (f"Application error: {error}")
        return False, f"I couldn't open {application}."

if __name__=="__main__":
    success, message = open_application("notepad")
    print(message)