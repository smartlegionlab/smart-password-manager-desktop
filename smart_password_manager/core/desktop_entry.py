# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
import os
import shutil
import subprocess
import sys
from pathlib import Path
from typing import List, Optional

from smart_password_manager.core.configs.base_config import BaseConfig
from smart_password_manager.ui import icons

CONFIG = BaseConfig()
APP_ID = "smart-password-manager"
APP_NAME = CONFIG.app_name
APP_COMMENT = "Deterministic smart password manager"
GENERATED_FIELD = "X-Smart-Password-Manager-Generated"
CATEGORIES = "Utility;Security;"
ICON_SIZE = 512


def is_supported() -> bool:
    return sys.platform.startswith("linux")


def applications_dir() -> Path:
    return Path.home() / ".local" / "share" / "applications"


def menu_entry_path() -> Path:
    return applications_dir() / f"{APP_ID}.desktop"


def desktop_dir() -> Path:
    override = os.environ.get("XDG_DESKTOP_DIR")
    if override:
        return Path(override).expanduser()
    tool = shutil.which("xdg-user-dir")
    if tool:
        try:
            result = subprocess.run(
                [tool, "DESKTOP"],
                check=False,
                timeout=3,
                capture_output=True,
                text=True,
            )
            value = (result.stdout or "").strip()
            if value and value != str(Path.home()):
                return Path(value)
        except (OSError, subprocess.SubprocessError):
            pass
    return Path.home() / "Desktop"


def desktop_entry_path() -> Path:
    return desktop_dir() / f"{APP_ID}.desktop"


def interpreter_path() -> str:
    if getattr(sys, "frozen", False) and sys.executable:
        return os.path.abspath(sys.executable)
    if sys.prefix != sys.base_prefix:
        venv_python = Path(sys.prefix) / "bin" / "python"
        if venv_python.exists():
            return str(venv_python)
    if sys.executable:
        return os.path.abspath(sys.executable)
    return "python3"


def launcher_command() -> str:
    script = Path(sys.argv[0]).expanduser()
    try:
        script = script.resolve()
    except OSError:
        pass
    python = interpreter_path()
    if script.suffix == ".py" and script.exists():
        return f'"{python}" "{script}"'
    if script.exists():
        return f'"{script}"'
    return f'"{python}"'


def generated_icon_path() -> Path:
    return (
        Path.home()
        / ".local"
        / "share"
        / "icons"
        / "hicolor"
        / f"{ICON_SIZE}x{ICON_SIZE}"
        / "apps"
        / f"{APP_ID}.png"
    )


def icon_path() -> str:
    if icons.PROJECT_ICON.exists():
        return str(icons.PROJECT_ICON)
    generated = generated_icon_path()
    if not generated.exists():
        icons.write_icon_file(generated, ICON_SIZE)
    if generated.exists():
        return str(generated)
    return "applications-utilities"


def render_entry(exec_command: Optional[str] = None, icon: Optional[str] = None) -> str:
    lines = [
        "[Desktop Entry]",
        f"{GENERATED_FIELD}=true",
        "Type=Application",
        f"Version={CONFIG.version}",
        f"Name={APP_NAME}",
        f"Comment={APP_COMMENT}",
        f"Exec={exec_command or launcher_command()}",
        f"Icon={icon or icon_path()}",
        "Terminal=false",
        f"Categories={CATEGORIES}",
        "StartupNotify=true",
        "Keywords=password;manager;security;deterministic;",
    ]
    return "\n".join(lines) + "\n"


def write_entry(path: Path) -> bool:
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(render_entry(), encoding="utf-8")
        path.chmod(0o755)
    except OSError:
        return False
    return True


def create_menu_entry() -> bool:
    written = write_entry(menu_entry_path())
    if written:
        refresh_menu_database()
    return written


def create_desktop_entry() -> bool:
    if not desktop_dir().is_dir():
        return False
    written = write_entry(desktop_entry_path())
    if written:
        refresh_menu_database()
    return written


def remove_entry(path: Path) -> bool:
    path = Path(path)
    try:
        if not path.exists():
            return False
        content = path.read_text(encoding="utf-8", errors="ignore")
        if GENERATED_FIELD not in content:
            return False
        path.unlink()
    except OSError:
        return False
    refresh_menu_database()
    return True


def remove_menu_entry() -> bool:
    return remove_entry(menu_entry_path())


def remove_desktop_entry() -> bool:
    return remove_entry(desktop_entry_path())


def existing_entries() -> List[str]:
    found = []
    for path in (menu_entry_path(), desktop_entry_path()):
        if path.exists():
            found.append(str(path))
    return found


def refresh_menu_database() -> bool:
    tool = shutil.which("update-desktop-database")
    if not tool:
        return False
    directory = applications_dir()
    if not directory.is_dir():
        return False
    try:
        subprocess.run(
            [tool, str(directory)],
            check=False,
            timeout=10,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    except (OSError, subprocess.SubprocessError):
        return False
    return True
