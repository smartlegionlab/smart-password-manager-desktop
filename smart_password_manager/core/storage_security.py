import os
from pathlib import Path


def secure_storage_permissions(storage_path):
    storage = Path(storage_path).expanduser()
    directory = storage.parent
    if directory.is_dir():
        try:
            os.chmod(directory, 0o700)
        except OSError:
            pass
    if storage.is_file():
        try:
            os.chmod(storage, 0o600)
        except OSError:
            pass
