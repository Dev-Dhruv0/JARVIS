class WindowsAudioController:
    """Control the default Windows audio endpoint."""

    def __init__(self):
        try:
            from pycaw.pycaw import AudioUtilities
        except ImportError as error:
            raise RuntimeError(
                "Windows audio control requires the 'pycaw' package."
            ) from error

        self._device = AudioUtilities.GetSpeakers()
        self._volume = self._device.EndpointVolume

    def volume_up(self) -> None:
        """Increase the system volume by one Windows volume step."""

        self._volume.VolumeStepUp(None)

    def volume_down(self) -> None:
        """Decrease the system volume by one Windows volume step."""

        self._volume.VolumeStepDown(None)

    def mute(self) -> None:
        """Mute the system audio output."""

        self._volume.SetMute(1, None)

    def unmute(self) -> None:
        """Unmute the system audio output."""

        self._volume.SetMute(0, None)
