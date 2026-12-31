import os

class WindowsBrowserController:
    """Open URLs using the user's default Windows browser."""

    def open_url(self, url: str) -> None:
        """Open a URL using the system's default browser."""

        os.startfile(url)