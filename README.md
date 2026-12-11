# Smart Password Manager Desktop <sup>v4.1.3</sup>

[![Release](https://img.shields.io/github/v/release/smartlegionlab/smart-password-manager-desktop)](https://github.com/smartlegionlab/smart-password-manager-desktop/releases)
[![Stars](https://img.shields.io/github/stars/smartlegionlab/smart-password-manager-desktop?style=flat)](https://github.com/smartlegionlab/smart-password-manager-desktop/stargazers)
[![Forks](https://img.shields.io/github/forks/smartlegionlab/smart-password-manager-desktop?style=flat)](https://github.com/smartlegionlab/smart-password-manager-desktop/forks)
[![License](https://img.shields.io/github/license/smartlegionlab/smart-password-manager-desktop)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.8%2B-blue)](https://python.org)
[![PyQt5](https://img.shields.io/badge/PyQt5-5.15-green)](https://pypi.org/project/PyQt5/)
[![Platform](https://img.shields.io/badge/platform-linux-lightgrey)](https://kernel.org)
[![Tests](https://img.shields.io/badge/tests-pytest-informational)](tests)

Linux desktop application for deterministic password generation. A password is
derived from a secret phrase and is never stored. The storage file keeps only
metadata: the description, the password length and the public verification key.

![Main](https://github.com/smartlegionlab/smart-password-manager-desktop/raw/master/data/images/smartpassman1.png)

Related project: [Smart Token Manager](https://github.com/smartlegionlab/smart-token-manager)
applies the same regeneration model to API tokens and similar secrets.

---

## Storage model

The storage file `~/.config/smart_password_manager/passwords.json` contains one
record per service:

| Field       | Content                                                 |
|-------------|---------------------------------------------------------|
| Description | Human readable name, up to 255 characters               |
| Length      | Password length, 12 to 100 characters                   |
| Public key  | SHA-256 derived verification key of the secret phrase   |

The public key is the storage key of a record.

Not stored: the password, the secret phrase, the private key.

The storage file, the export file and the QR payload contain the public key,
the description and the length only. A reader of the storage file can verify a
guess of the secret phrase offline, so treat the file as private metadata.

---

## How it works

Character set: `!@#$%^&*()_+-=[]{};:,.<>?/A-Za-z0-9`.

1. The secret phrase is expanded into a private key and a public key with
   SHA-256 chaining. Private key iterations: 15 to 30, public key iterations:
   45 to 60, dynamic per secret.
2. The password is the first N characters of the deterministic stream produced
   by the private key, N is the stored length.
3. The public key is derived again on every retrieval and compared with the
   stored one. A mismatch raises an error, no partial output is produced.
4. The same secret phrase and the same length always give the same password.
   A different length gives a different password: the first characters are
   kept, the rest is added or removed.

The derivation core is provided by [smartpasslib](https://github.com/smartlegionlab/smartpasslib).

---

## Limits

| Parameter     | Value                                                 |
|---------------|-------------------------------------------------------|
| Secret phrase | Minimum 12 characters, no upper limit, case sensitive |
| Password      | 12 to 100 characters                                  |
| Description   | 1 to 255 characters, quotes and backslash rejected    |

---

## Requirements

- Linux with a desktop environment that supports `.desktop` files
- Python 3.8 or newer
- PyQt5 5.15
- `smartpasslib`
- `qrcode` for the QR dialog, `pillow` for the image output
- X11 or Wayland session

Windows and macOS are not supported: the storage path and the menu integration
follow Linux conventions.

---

## Install

One command:

```bash
curl -fsSL https://raw.githubusercontent.com/smartlegionlab/smart-password-manager-desktop/master/install.sh | bash
```

The installer clones the repository into a temporary directory, copies the
application to `~/.local/share/smart-password-manager`, creates a virtual
environment, installs the dependencies, adds the launcher
`~/.local/bin/smart-password-manager`, registers the application menu entry and
removes the temporary clone. Your data is not touched.

After installation:

```bash
smart-password-manager
```

To create the desktop shortcut during installation:

```bash
export SPM_CREATE_DESKTOP_SHORTCUT=1
curl -fsSL https://raw.githubusercontent.com/smartlegionlab/smart-password-manager-desktop/master/install.sh | bash
```

The variable must be exported or passed to `bash`, not to `curl`: in a pipeline
an inline assignment applies only to the left side.

### Removal

```bash
curl -fsSL https://raw.githubusercontent.com/smartlegionlab/smart-password-manager-desktop/master/uninstall.sh | bash
```

The uninstaller stops running instances and removes the application directory,
the launcher, the menu entry and the desktop shortcut. Password metadata in
`~/.config/smart_password_manager` is kept. Add `--purge` to remove it as well.

### From source

```bash
git clone https://github.com/smartlegionlab/smart-password-manager-desktop.git
cd smart-password-manager-desktop
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

This is a desktop application, not a library: it is not installed with
`pip install .` and is not published to PyPI. `./install.sh` works from a local
checkout as well: the script detects its own directory and installs from it
instead of cloning.

### Paths

| Item                      | Path                                                            |
|---------------------------|-----------------------------------------------------------------|
| Application files         | `~/.local/share/smart-password-manager/`                        |
| Virtual environment       | `~/.local/share/smart-password-manager/venv/`                   |
| Launcher                  | `~/.local/bin/smart-password-manager`                           |
| Application menu entry    | `~/.local/share/applications/smart-password-manager.desktop`    |
| Desktop shortcut (opt-in) | `~/Desktop/smart-password-manager.desktop`                      |
| Password metadata         | `~/.config/smart_password_manager/passwords.json`               |

---

## Running

```bash
python app.py
```

The storage directory `~/.config/smart_password_manager` and the storage file
are created on first write. The file is written by the storage layer of
`smartpasslib` as indented JSON. A corrupted file is reported on load and
treated as empty, so keep an export as a backup.

---

## Usage

1. `Add`: enter a description, the secret phrase and the password length. The
   generated password is shown and can be copied.
2. `Get`: select a row, enter the secret phrase. The password is rebuilt and can
   be copied.
3. `Edit`: change the description or the length. A length change produces a
   different password.
4. `Delete`: remove the record. The password stays reproducible as long as the
   secret phrase is known.
5. `Export` and `Import`: move records between devices as JSON. The file name is
   generated with a timestamp, the format can be readable or minified.
6. `QR`: show a single record as a compact payload for the Android application.
7. `Tools -> Create Desktop Shortcut...`: create or remove a launcher that points
   to the running copy of the application.

### Keyboard shortcuts

| Shortcut       | Action                             |
|----------------|------------------------------------|
| `F1`           | Help                               |
| `Ctrl+Q`       | Exit                               |
| `Ctrl+N`       | Create new password                |
| `Ctrl+/`       | Keyboard shortcuts                 |
| `Ctrl+A`       | About                              |
| `Ctrl+I`       | Import passwords                   |
| `Ctrl+E`       | Export passwords                   |
| `Ctrl+R`       | QR code for the selected password  |
| `Ctrl+G`       | Get password                       |
| `Ctrl+Shift+E` | Edit password                      |
| `Del`          | Delete password                    |
| `Ctrl+D`       | Disclaimer                         |
| `Ctrl+L`       | License                            |
| `Ctrl+Alt+S`   | Create desktop shortcut            |
| `F5`           | Refresh list                       |
| `Enter`        | Get password for the selected row  |

### Context menu

Right click on a row: `Get Password`, `Edit Metadata`, `Show QR Code`,
`Delete Entry`.

---

## Desktop integration

The application menu entry is created by `install.sh`. The in-app dialog
(`Tools -> Create Desktop Shortcut...`, `Ctrl+Alt+S`) is useful when the
application runs from a working copy: the generated entry points to the running
instance instead of `~/.local/share/`.

- The entry carries the marker `X-Smart-Password-Manager-Generated=true`.
- The dialog creates entries for the application menu and for the Desktop, and
  removes entries that carry the marker. Entries created by the installer are
  not removed by the dialog.
- After creation the desktop database is refreshed with
  `update-desktop-database` when the tool is available.
- On GNOME a desktop shortcut may show an "Unsecured Application Launcher"
  warning. Right click and choose "Allow Launching" once.

---

## Encoding core

The derivation is done by `smartpasslib`.

```python
from smartpasslib import SmartPasswordMaster

public_key = SmartPasswordMaster.generate_public_key(secret="RiverStone-Lantern-42")
password = SmartPasswordMaster.generate_smart_password(secret="RiverStone-Lantern-42", length=20)

assert SmartPasswordMaster.check_public_key("RiverStone-Lantern-42", public_key)
```

The record model and the storage layer of the application keep the public key,
the description and the length. Restoration derives the public key again and
compares it with the stored one before the password is rebuilt.

```python
from smartpasslib import SmartPassword

record = SmartPassword(public_key=public_key, description="GitHub", length=20)
```

---

## Verification rules

- The public key is derived and compared with the stored one before any
  restoration. A mismatch produces no password.
- A description change never touches the public key.
- Import does not overwrite an existing record with the same public key.
- The length is validated against the supported range on every load.

---

## Security notes

- There is no recovery mechanism. A lost secret phrase means a lost password.
- A single secret phrase can protect many records; each record stores its own
  public key together with the description and the length.
- A weak secret phrase allows offline verification of guesses against the public
  key. Use a long phrase, never a dictionary word.
- A leaked storage file does not reveal a password, but it reveals the length
  and allows offline guessing. Export the storage file as a backup and store it
  as private metadata.
- Test restoration on a non essential account before production use.

---

## Development

```bash
pip install -r requirements.txt
python -m pytest -q
```

The GUI tests run headless with `QT_QPA_PLATFORM=offscreen`. All tests use
temporary directories, the real `~/.config/smart_password_manager` is never
read, written or removed.

---

## Ecosystem

[Smart Passwords Ecosystem](https://smartlegionlab.github.io/ecosystems/smart-passwords-ecosystem.html)

Core libraries: [smartpasslib](https://github.com/smartlegionlab/smartpasslib),
[smartpasslib-rs](https://github.com/smartlegionlab/smartpasslib-rs),
[smartpasslib-js](https://github.com/smartlegionlab/smartpasslib-js),
[smartpasslib-kotlin](https://github.com/smartlegionlab/smartpasslib-kotlin),
[smartpasslib-go](https://github.com/smartlegionlab/smartpasslib-go),
[smartpasslib-csharp](https://github.com/smartlegionlab/smartpasslib-csharp).

Related applications:

- [Smart Token Manager](https://github.com/smartlegionlab/smart-token-manager) - tokens and secrets
- [Web Smart Password Manager](https://github.com/smartlegionlab/smart-password-manager-web)
- [Android Smart Password Manager](https://github.com/smartlegionlab/smart-password-manager-android)
- [CLI Smart Password Manager (Python)](https://github.com/smartlegionlab/clipassman)
- [CLI Smart Password Generator (Python)](https://github.com/smartlegionlab/clipassgen)
- [Desktop Smart Password Manager (C#)](https://github.com/smartlegionlab/SmartPasswordManagerCsharpDesktop)
- [Desktop Smart Password Manager (Rust, GUI)](https://github.com/smartlegionlab/smart-password-manager-gui-rs)
- [Desktop Smart Password Manager (Rust, TUI)](https://github.com/smartlegionlab/smart-password-manager-tui-rs)

The storage format is shared with the CLI tools of the ecosystem, export files
are compatible across the tools.

---

## Interface

![Main Interface 2](https://github.com/smartlegionlab/smart-password-manager-desktop/raw/master/data/images/smartpassman2.png)

![Main Interface 3](https://github.com/smartlegionlab/smart-password-manager-desktop/raw/master/data/images/smartpassman3.png)

![Main Interface 4](https://github.com/smartlegionlab/smart-password-manager-desktop/raw/master/data/images/smartpassman4.png)

---

## Disclaimer

By using this software, you agree to the full disclaimer terms.

Summary: software is provided "AS IS" without warranty. You assume all risks.

Full legal disclaimer: [DISCLAIMER.md](https://github.com/smartlegionlab/smart-password-manager-desktop/blob/master/DISCLAIMER.md)

---

## License

BSD 3-Clause License. See [LICENSE](LICENSE).

Copyright (c) 2026, Alexander Suvorov
