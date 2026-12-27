import ctypes
from ctypes import wintypes
from pathlib import Path
from uuid import UUID


class GUID(ctypes.Structure):
    """Windows GUID structure."""

    _fields_ = [
        ("Data1", wintypes.DWORD),
        ("Data2", wintypes.WORD),
        ("Data3", wintypes.WORD),
        ("Data4", wintypes.BYTE * 8),
    ]

    @classmethod
    def from_uuid(cls, value: UUID):
        """Create a Windows GUID from a Python UUID."""
        data = value.bytes_le

        guid = cls()
        guid.Data1 = int.from_bytes(data[0:4], "little")
        guid.Data2 = int.from_bytes(data[4:6], "little")
        guid.Data3 = int.from_bytes(data[6:8], "little")

        for index, byte in enumerate(data[8:16]):
            guid.Data4[index] = byte

        return guid


KNOWN_FOLDERS = {
    "desktop": UUID("B4BFCC3A-DB2C-424C-B029-7FE99A87C641"),
    "documents": UUID("FDD39AD0-238F-46AF-ADB4-6C85480369C7"),
    "downloads": UUID("374DE290-123F-4565-9164-39C4925E467B"),
    "pictures": UUID("33E28130-4E1E-4676-835A-98395C3BC3BB"),
    "videos": UUID("18989B1D-99B5-455B-841C-AB7C74E4DDFC"),
    "music": UUID("4BD8D571-6D19-48D3-BE97-422220080E43"),
}


def resolve_known_folder(name: str) -> Path | None:
    """Resolve a Windows known folder to its actual filesystem path."""

    normalized_name = " ".join(name.lower().strip().split())

    folder_uuid = KNOWN_FOLDERS.get(normalized_name)

    if folder_uuid is None:
        return None

    folder_id = GUID.from_uuid(folder_uuid)

    path_pointer = ctypes.c_wchar_p()

    result = ctypes.windll.shell32.SHGetKnownFolderPath(
        ctypes.byref(folder_id),
        0,
        None,
        ctypes.byref(path_pointer),
    )

    if result != 0:
        return None

    try:
        return Path(path_pointer.value)
    finally:
        ctypes.windll.ole32.CoTaskMemFree(path_pointer)