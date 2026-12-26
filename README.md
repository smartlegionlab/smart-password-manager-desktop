# Smart Password Manager Desktop <sup>v4.2.0</sup>

---

[![GitHub top language](https://img.shields.io/github/languages/top/smartlegionlab/smart-password-manager-desktop)](https://github.com/smartlegionlab/smart-password-manager-desktop)
[![GitHub license](https://img.shields.io/github/license/smartlegionlab/smart-password-manager-desktop)](https://github.com/smartlegionlab/smart-password-manager-desktop/blob/master/LICENSE)
[![GitHub release](https://img.shields.io/github/v/release/smartlegionlab/smart-password-manager-desktop)](https://github.com/smartlegionlab/smart-password-manager-desktop/)
[![GitHub stars](https://img.shields.io/github/stars/smartlegionlab/smart-password-manager-desktop?style=social)](https://github.com/smartlegionlab/smart-password-manager-desktop/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/smartlegionlab/smart-password-manager-desktop?style=social)](https://github.com/smartlegionlab/smart-password-manager-desktop/network/members)
![Platform](https://img.shields.io/badge/platform-linux-lightgrey)
[![Website](https://img.shields.io/badge/website-smartlegionlab.github.io-blue)](https://smartlegionlab.github.io/projects/smart-password-manager-desktop.html)

---

**Linux desktop manager for deterministic smart passwords. Generate, manage, and retrieve passwords without storing them. Your secret phrase is the only key you need.**

**Decentralized by Design**: Unlike traditional password managers that keep an encrypted vault, Smart
Password Manager has nothing to encrypt and nothing to leak. Passwords and secret phrases are never
stored and never written to disk. They exist in memory while a dialog is open and are generated on the
fly from the secret phrase on every request - **no cloud, no database, no third party**.

The storage file holds metadata only: the description, the length and the public verification key of the
secret phrase. That data is safe by itself: it contains no password, no secret phrase and no reversible
form of either.

The same regeneration model is implemented for API tokens and similar secrets in
[Smart Token Manager](https://github.com/smartlegionlab/smart-token-manager).

---

## Interface

![Main Interface 1](https://github.com/smartlegionlab/smart-password-manager-desktop/raw/master/data/images/smartpassman1.png)

![Main Interface 2](https://github.com/smartlegionlab/smart-password-manager-desktop/raw/master/data/images/smartpassman2.png)

![Main Interface 3](https://github.com/smartlegionlab/smart-password-manager-desktop/raw/master/data/images/smartpassman3.png)

![Main Interface 4](https://github.com/smartlegionlab/smart-password-manager-desktop/raw/master/data/images/smartpassman4.png)

---

## Core Principles

- **Zero-Storage Security**: Passwords and secret phrases are never stored, never encrypted and never transmitted
- **Decentralized Architecture**: No central servers, no cloud dependency, no third party
- **Decentralized by Design**: No cloud, no database, no third party involved
- **Generated on the Fly**: A password is computed from the secret phrase at request time and lives only in memory
- **Deterministic Regeneration**: Passwords are recreated identically from your secret phrase
- **Metadata Only**: Only descriptions, lengths and non-reversible verification keys are written to disk
- **Local Processing**: All cryptographic operations happen on your device
- **On-Demand Discovery**: Passwords exist only when you generate them

**What You Can Do:**
1. **Create Smart Passwords**: Generate deterministic passwords from secret phrases
2. **Store Metadata Securely**: Keep password descriptions and lengths without storing passwords
3. **Regenerate Passwords**: Recreate passwords anytime using your secret phrase
4. **Manage Services**: Organize passwords for different accounts and services
5. **Edit Metadata**: Update password descriptions and lengths
6. **Copy to Clipboard**: One-click password copying for easy use
7. **Verify Secrets**: Prove knowledge of secrets without exposing them
8. **Export/Import**: Backup and restore your password metadata

## Key Features

- **No Password Database**: Passwords are never stored; records keep descriptions, lengths and public keys
- **Deterministic**: Same secret phrase and same length always give the same password
- **Public Key Verification**: A secret phrase is verified before a password is rebuilt
- **Table View**: See all your password metadata at a glance, with search and filtering
- **Edit Functionality**: Update descriptions and lengths
- **Secure Input**: Hidden secret phrase entry with show/hide toggle
- **Copy to Clipboard**: Password copying from every dialog
- **Export/Import**: Backup and restore of metadata as JSON
- **Offline**: No web dependencies, no internet connection required
- **Linux Desktop Integration**: Application menu entry and desktop shortcut (Linux only)
- **QR Code Export**: Transfer password metadata to the Android app via QR code
- **Dark Theme Interface**: Easy on the eyes during extended use

## Security Model

- **Nothing to Encrypt**: There is no vault to protect. Passwords and secret phrases are never written to
  disk, so a copy of the storage file cannot be decrypted into a password
- **Proof of Knowledge**: Public keys verify secrets without exposing them
- **No Third Party**: You control your secrets completely
- **Deterministic Security**: Same secret + length = same password, always
- **Metadata Separation**: Only non-sensitive data is stored, separately from verification
- **Restricted Storage**: The metadata directory is created with mode `0700` and the storage file with
  mode `0600`, so other local users cannot read descriptions or public keys
- **Clipboard Hygiene**: A copied password is removed from the clipboard after 30 seconds if it was not
  replaced in the meantime. Desktop clipboard managers may still keep their own history
- **Local Processing**: No data leaves your computer
- **No Recovery Backdoors**: Lost secret = permanently lost access (by design)

---

## Research Paradigms & Publications

- **[Pointer-Based Security Paradigm](https://doi.org/10.5281/zenodo.17204738)** - Architectural Shift from Data Protection to Data Non-Existence
- **[Local Data Regeneration Paradigm](https://doi.org/10.5281/zenodo.17264327)** - Ontological Shift from Data Transmission to Synchronous State Discovery

---

## Technical Foundation

Powered by [**smartpasslib**](https://github.com/smartlegionlab/smartpasslib) - The core library for deterministic password generation.

**Key derivation:**

| Key Type    | Iterations              | Purpose                                               |
|-------------|-------------------------|-------------------------------------------------------|
| Private Key | 15-30 (dynamic)         | Password generation (never stored, never transmitted) |
| Public Key  | 45-60 (dynamic)         | Verification (stored locally)                         |

**Character Set (Google-compatible):**
```
!@#$%^&*()_+-=[]{};:,.<>?/ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789abcdefghijklmnopqrstuvwxyz
```

**Validation Rules:**
- Secret phrase: minimum 12 characters
- Password length: 12-100 characters

**Decentralized Architecture**:
- No central authority required
- Metadata can be synced via any channel
- Your security depends only on your secret phrase
- Works offline - no internet connection required

**What's NOT stored**:
- Your secret phrase
- The actual password
- Any reversible password data

**What IS stored** (in `~/.config/smart_password_manager/passwords.json`):
- Public verification key (SHA-256 based key of the secret phrase)
- Service description
- Password length parameter

The public key is the storage key of a record. The file is plain JSON, it is not
encrypted and it does not need to be: it holds no password and no secret phrase.
The password is generated on the fly from the secret phrase each time it is
requested, and the stored length and public key are only used to verify the
phrase and to reproduce the same result.

The file is written by the storage layer of `smartpasslib`. A corrupted file is
reported on load and treated as empty, so keep an export as a backup.

---

## File Locations

Configuration files are stored in:

| Platform | Configuration Path                                                |
|----------|-------------------------------------------------------------------|
| Linux    | `~/.config/smart_password_manager/passwords.json`                 |

This is the only file the application writes. It contains metadata only, no
passwords and no secret phrases. The application sets mode `0700` on
`~/.config/smart_password_manager` and mode `0600` on `passwords.json` at
startup, including files created by earlier versions.

---

## Installation

There are **two independent ways** to use this application:

- **Run from source** - clone the repo, create a virtual environment, launch manually. Nothing is installed system-wide.
- **Install system-wide** - one command creates a menu entry. Desktop shortcut is opt-in.

Choose one. They are not meant to be combined.

---

### Option 1 - Run from Source (no system install)

Use this if you just want to try the app or run it manually from a folder.

**Requirements:** Python 3.10+, git.

```bash
git clone https://github.com/smartlegionlab/smart-password-manager-desktop.git
cd smart-password-manager-desktop
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

To run it again later:

```bash
cd smart-password-manager-desktop
source venv/bin/activate
python app.py
```

Nothing is installed system-wide. The app runs from this folder.

---

### Option 2 - Install System-Wide (recommended)

Use this if you want the app in your application menu.

**Requirements:** Python 3.10+, git, curl, Linux desktop with `.desktop` support.

#### One-command install

```bash
curl -fsSL https://raw.githubusercontent.com/smartlegionlab/smart-password-manager-desktop/master/install.sh | bash
```

**What the installer does:**

1. Downloads the source code from GitHub.
2. Installs the application to `~/.local/share/smart-password-manager/`.
   No root, no sudo - everything lives inside your home directory.
3. Creates a dedicated Python virtual environment at
   `~/.local/share/smart-password-manager/venv/` and installs dependencies into it.
4. Adds the launcher `~/.local/bin/smart-password-manager`, which runs the
   application with the venv Python. No `source venv/bin/activate` is required.
5. Registers the app in your desktop environment by creating
   `~/.local/share/applications/smart-password-manager.desktop` and refreshes
   the desktop database, so the menu entry appears without a full re-login on
   most systems.

**Launch after install:**
- `smart-password-manager` in a terminal
- Application menu -> **Smart Password Manager**

**Desktop shortcut (opt-in):**

By default, no Desktop shortcut is created. This is intentional - on GNOME
(default on Ubuntu), desktop icons are hidden by default, which would make
a shortcut invisible and confusing.

To also create a Desktop shortcut during install, pass the
`SPM_CREATE_DESKTOP_SHORTCUT=1` environment variable to **bash** - the
second command in the pipeline:

```bash
curl -fsSL https://raw.githubusercontent.com/smartlegionlab/smart-password-manager-desktop/master/install.sh | SPM_CREATE_DESKTOP_SHORTCUT=1 bash
```

Or export it first, then run the normal installer:

```bash
export SPM_CREATE_DESKTOP_SHORTCUT=1
curl -fsSL https://raw.githubusercontent.com/smartlegionlab/smart-password-manager-desktop/master/install.sh | bash
```

> **Note:** Writing `SPM_CREATE_DESKTOP_SHORTCUT=1 curl ... | bash` does
> **not** work - in a shell pipeline, an environment variable prefix applies
> only to the command on the **left** side of the `|`. The variable never
> reaches `bash`, which is on the right side. Pass it to `bash` directly, or
> `export` it beforehand.

Alternatively, after install, open the app and use
**Tools -> Create Desktop Shortcut...** - it supports both the application menu
and the Desktop, and shows exactly what it will do.

**Notes:**
- On GNOME (default on Ubuntu), desktop icons may be hidden by default. Enable Desktop Icons in GNOME Tweaks to see the shortcut.
- The Desktop shortcut may show an **"Unsecured Application Launcher"** warning. Right-click -> **Allow Launching** (one-time action).
- If the menu entry does not appear immediately, log out and back in.

#### Alternative - install from a cloned repo

If you already cloned the repository, you can run the installer locally:

```bash
cd smart-password-manager-desktop
./install.sh
```

It works the same way and installs from the local checkout instead of cloning.
It ignores any local `venv/` and creates its own under `~/.local/share/smart-password-manager/venv/`.

---

### Uninstall

```bash
curl -fsSL https://raw.githubusercontent.com/smartlegionlab/smart-password-manager-desktop/master/uninstall.sh | bash
```

**What the uninstaller removes:**
- `~/.local/share/smart-password-manager/` - the application and its venv
- `~/.local/bin/smart-password-manager` - the launcher
- `~/.local/share/applications/smart-password-manager.desktop` - the menu entry
- `~/Desktop/smart-password-manager.desktop` - the Desktop shortcut (if present)

**What the uninstaller never touches:**
- `~/.config/smart_password_manager/passwords.json` - your password metadata.
  It is your data. Only you decide what to do with it.

To remove your data as well, run the uninstaller with `--purge`:

```bash
curl -fsSL https://raw.githubusercontent.com/smartlegionlab/smart-password-manager-desktop/master/uninstall.sh | bash -s -- --purge
```

---

### Installation Paths

| Item                           | Path                                                          |
|--------------------------------|---------------------------------------------------------------|
| Application files              | `~/.local/share/smart-password-manager/`                      |
| Virtual environment            | `~/.local/share/smart-password-manager/venv/`                 |
| Launcher                       | `~/.local/bin/smart-password-manager`                         |
| Application menu entry         | `~/.local/share/applications/smart-password-manager.desktop`  |
| Desktop shortcut (opt-in)      | `~/Desktop/smart-password-manager.desktop`                    |
| User data (passwords metadata) | `~/.config/smart_password_manager/passwords.json`             |

---

## Quick Usage Guide

### Creating Your First Password
1. Click **Add** button
2. Enter service description (e.g., "GitHub Account")
3. Enter your secret phrase (minimum 12 characters, never stored)
   - Good examples: `"MyStrongSecretPhrase2026!"` or `"P@ssw0rd!LongSecret"`
4. Set password length (12-100 characters, 16-24 recommended)
5. Click **Create Password** - the password appears and can be copied

One secret phrase can be used for one record only: a second record with the same
secret phrase is rejected as a duplicate.

### Retrieving a Password
1. Find service in table
2. Click **Get** button
3. Enter your secret phrase
4. Password regenerates identically for copying

### Editing Password Metadata
1. Click **Edit** button next to password
2. Update description or change length
3. Receive warning if changing length
4. Confirm changes

### Deleting an Entry
1. Click **Delete** button
2. Confirm deletion
3. Only metadata removed - the password can be recreated from the secret phrase

### Exporting Passwords
1. Go to **File -> Export passwords...**
2. Choose export format (readable or minified JSON)
3. Select location (filename is auto-generated with timestamp: `passwords_export_YYYYMMDD_HHMMSS.json`)
4. You can rename the file if needed
5. Click **Export**

**Note**: Auto-generated timestamps prevent accidental file overwrites when exporting multiple times to the same folder.

### Importing Passwords
1. Go to **File -> Import passwords...**
2. Select previously exported JSON file
3. Review import summary (added and skipped entries)
4. Click **OK** to refresh the view

Records whose public key is already present are skipped, never overwritten. The
optional `_metadata` block of the export file is ignored on import.

---

## Core Components

### Main Interface Features

**Password Table:**
- **Description**: Service name or account identifier
- **Length**: Password character count
- **QR**: Generate QR code for mobile import
- **Get**: Regenerate password with secret phrase
- **Edit**: Modify description and length
- **Delete**: Remove entry (metadata only)

**Action Buttons:**
- **Add**: Create new password entry
- **Import**: Import password metadata from a JSON file
- **Export**: Export password metadata to a JSON file
- **Help**: Detailed usage instructions
- **Exit**: Close application with confirmation

**Security Features:**
- Secret phrase hidden by default
- Show/hide toggle for verification
- Copy to clipboard with visual feedback
- No internet connectivity required

---

### Desktop Integration (Linux)

> **Note:** If you installed the app via `install.sh`, the application menu
> entry is already created automatically. The in-app option described below
> is useful when you run the app manually from a custom location, or when
> you want to add a Desktop shortcut on demand. It is also the recommended
> way for development: it creates a shortcut pointing to the **currently
> running instance** (your working copy), not to a copy under
> `~/.local/share/`.

**Creating Application Shortcuts:**

The application allows you to create desktop entries directly from the menu:

1. **Go to Tools -> Create Desktop Shortcut...** (or press `Ctrl+Alt+S`)
2. **Choose locations:**
   - [x] Application menu (`~/.local/share/applications/`) - adds to the system app menu
   - [ ] Desktop (`~/Desktop/`) - creates shortcut on the desktop
3. **Click "Create Entry"**

**What happens:**
- Creates `.desktop` file(s) with proper configuration
- Sets executable permissions automatically
- Uses the application icon
- Writes the marker `X-Smart-Password-Manager-Generated=true` into the entry
- Refreshes the desktop database with `update-desktop-database` when available

**Removing entries:**
- **Remove Entry** in the same dialog removes only entries that carry the
  marker, that is entries created by the application.
- Entries created by `install.sh` are not affected by the dialog; use
  `uninstall.sh` for those.

**After creation:**
- **Application Menu**: the entry appears after the database refresh, a re-login is rarely needed
- **Desktop shortcut**: May show "Unsecured Application Launcher" warning
  - Right-click on shortcut -> "Allow Launching" or "Trust"
  - This is a one-time security confirmation

**Note:** This feature is only available on Linux systems with desktop environments that support `.desktop` files (GNOME, KDE, XFCE, etc.).

---

### QR Code Export to Mobile

The application allows you to export password metadata to the **Smart Password Manager Android** app via QR code:

**How to use:**
1. Select any password in the table
2. Click the **QR** button, press **Ctrl+R**, or right-click and choose **Show QR Code**
3. A dialog with QR code will appear containing the password metadata
4. Open the Android app and scan the QR code
5. The password entry will be automatically added to your mobile device

**What's included in QR:**
- Password length
- Public verification key

**What's NOT included:**
- Password description
- Your secret phrase (never leaves your device)
- The actual password
- Any sensitive information

The secret phrase is never part of a QR payload, an export file or the storage
file: it is used in memory only and is never written anywhere.

**Security Note:** QR codes contain only metadata that is already stored locally. Your secret phrase and actual passwords are never embedded in QR codes.

---

### Keyboard Shortcuts

| Shortcut       | Action                                |
|----------------|---------------------------------------|
| `F1`           | Show help                             |
| `Ctrl+Q`       | Exit application                      |
| `Ctrl+N`       | Create new password                   |
| `Ctrl+/`       | Keyboard shortcuts                    |
| `Ctrl+A`       | About                                 |
| `Ctrl+I`       | Import passwords                      |
| `Ctrl+E`       | Export passwords                      |
| `Ctrl+R`       | Show QR code for selected password    |
| `Ctrl+G`       | Get password                          |
| `Ctrl+Shift+E` | Edit password                         |
| `Del`          | Delete password                       |
| `Ctrl+D`       | Show disclaimer                       |
| `Ctrl+L`       | Show license                          |
| `Ctrl+Alt+S`   | Create desktop shortcut               |
| `F5`           | Refresh list                          |
| `Enter`        | Get password (when item selected)     |
| Double click   | Get password (on a row)               |

### Context Menu

Right-click on any password row to access a context menu with all actions:

| Menu Item     | Action           | Description                   | Shortcut       |
|---------------|------------------|-------------------------------|----------------|
| Get Password  | One-click access | Generate and display password | `Ctrl+G`       |
| Edit          | Quick edit       | Modify description or length  | `Ctrl+Shift+E` |
| Show QR Code  | QR generation    | Export metadata to mobile     | `Ctrl+R`       |
| Delete        | Direct deletion  | Remove password metadata      | `Del`          |

The context menu mirrors the menu bar actions and keeps the table buttons for
one-click access.

---

### Dialogs Overview

**Password Creation Dialog:**
- Service description input
- Secret phrase entry (hidden/shown)
- Password length selector (12-100 characters)
- Grouped sections for clear organization

**Secret Entry Dialog (Get):**
- Shows the description of the selected record
- Hidden secret input
- Show/hide toggle
- Password display with copy to clipboard after verification

**Edit Dialog:**
- Description editing with a character counter and validation
- Length adjustment with warnings
- Visual feedback for changes

**Password Display Dialog:**
- Generated password display
- Copy to clipboard button
- Service description header
- Security notes

**Export/Import Dialog:**
- File selection with browse button
- Format options (pretty/minified JSON)
- Metadata inclusion toggle
- Import warnings and statistics

**Desktop Shortcut Dialog:**
- Target locations (application menu, Desktop)
- Create and remove entries created by the application
- Shows the entry command and the icon path

**QR Dialog:**
- QR code generation for the selected password
- Compact payload with the length and the public key
- Copy payload to clipboard button
- Link to the Android app for scanning
- White background with high contrast for easy scanning

---

## Advanced Usage

### Password Management Strategy

**For Multiple Accounts:**
```plaintext
Description Examples:
- GitHub Personal Account
- Work Email - Office 365
- Banking Portal - Chase
- Social Media - Twitter
- Cloud Storage - Dropbox

Length Strategy:
- Critical accounts: 20-24 characters
- Important accounts: 16-20 characters
- General accounts: 12-16 characters
```

### Secret Phrase Management

**Your secret phrase is the only key to all your passwords. Keep it safe, keep it secret.**

#### Minimum Requirements (enforced by the app):
- **At least 12 characters** - shorter secrets are not accepted
- **Case-sensitive** - "MySecret" and "mysecret" are different

#### Strong Secret Examples:
```
"MyStrongSecretPhrase2026!"   - mixed case + numbers + symbols
"P@ssw0rd!LongSecret"         - special chars + numbers + length
"КотБегемот2026НаДиете"       - Cyrillic + numbers
"Correct-Horse-Battery-42"    - memorable phrase with separator
```

#### Weak Secret Examples (avoid):
```
"password"                    - dictionary word, too short
"1234567890"                  - only digits, too short
"qwerty123"                   - keyboard pattern
"mysecret"                    - common phrase, too short
```

#### Best Practices:
1. **Unique per service** - Different secret for each account type
2. **Memorable but complex** - Phrases you can remember
3. **Case-sensitive** - exact case matching is enforced
4. **No digital storage** - Keep only in memory
5. **Backup plan** - Physical written backup in secure location
6. **Export regularly** - Backup metadata after adding new passwords
7. **One record per phrase** - The application rejects a second record with the same secret phrase

### No Recovery

**There is no "forgot password" button.** This is by design:

- No central server can reset your passwords
- No support team can recover your access
- Your secret phrase is the ONLY key

### Editing Strategy

**When to Edit:**
- Update service name after rebranding
- Change length for increased security
- Fix typos in descriptions
- Consolidate similar accounts

**Length Change Effects:**
- Increasing length: Password extended with new characters
- Decreasing length: Password truncated (first N characters kept)
- Consistency: First characters remain the same

### Backup Strategy

**Recommended workflow:**
1. Export metadata after adding new passwords
2. Store exports in secure, encrypted location
3. Keep exports across different machines for synchronization
4. Test import on a separate machine before relying on backups

---

## Ecosystem

[Smart Passwords Ecosystem](https://smartlegionlab.github.io/ecosystems/smart-passwords-ecosystem.html)

**Core Libraries:**
- **[smartpasslib](https://github.com/smartlegionlab/smartpasslib)** - Python
- **[smartpasslib-rs](https://github.com/smartlegionlab/smartpasslib-rs)** - Rust
- **[smartpasslib-js](https://github.com/smartlegionlab/smartpasslib-js)** - JavaScript
- **[smartpasslib-kotlin](https://github.com/smartlegionlab/smartpasslib-kotlin)** - Kotlin
- **[smartpasslib-go](https://github.com/smartlegionlab/smartpasslib-go)** - Go
- **[smartpasslib-csharp](https://github.com/smartlegionlab/smartpasslib-csharp)** - C#

**CLI Applications:**
- **[CLI Smart Password Manager (Python)](https://github.com/smartlegionlab/clipassman)**
- **[CLI Smart Password Generator (Python)](https://github.com/smartlegionlab/clipassgen)**
- **[CLI Smart Password Manager (C#)](https://github.com/smartlegionlab/SmartPasswordManagerCsharpCli)**
- **[CLI Smart Password Generator (C#)](https://github.com/smartlegionlab/SmartPasswordGeneratorCsharpCli)**
- **[CLI Smart Password Manager (Rust)](https://github.com/smartlegionlab/smart-password-manager-cli-rs)**

**Desktop Applications:**
- **[Desktop Smart Password Manager (Python)](https://github.com/smartlegionlab/smart-password-manager-desktop)** (this)
- **[Desktop Smart Password Manager (C#)](https://github.com/smartlegionlab/SmartPasswordManagerCsharpDesktop)**
- **[Desktop Smart Password Manager (Rust, GUI)](https://github.com/smartlegionlab/smart-password-manager-gui-rs)**
- **[Desktop Smart Password Manager (Rust, TUI)](https://github.com/smartlegionlab/smart-password-manager-tui-rs)**

**Other:**
- **[Web Smart Password Manager](https://github.com/smartlegionlab/smart-password-manager-web)**
- **[Android Smart Password Manager](https://github.com/smartlegionlab/smart-password-manager-android)**

**Related projects:**
- **[Smart Token Manager](https://github.com/smartlegionlab/smart-token-manager)** - the same regeneration model applied to API tokens and similar secrets

### Data Compatibility
- Uses same `~/.config/smart_password_manager/passwords.json` format as CLI tools
- Export files compatible across all ecosystem tools
- Consistent cryptographic operations across platforms

---

## Security Warnings

### Secret Phrase Security

**Your secret phrase is the cryptographic master key**

1. **Permanent data loss**: Lost secret phrase = irreversible loss of all derived passwords
2. **No recovery mechanisms**: No password recovery, no secret reset, no administrative override
3. **Deterministic generation**: Identical input (secret + length) = identical output (password)
4. **Single point of failure**: Secret phrase is the sole authentication factor for all passwords
5. **Secure storage required**: Digital storage of secret phrases is prohibited

**Critical**: Test password regeneration with non-essential accounts before production use

### Secret Phrase Strength

**The security of your passwords depends entirely on your secret phrase.**

- **Minimum 12 characters** is enforced by the application
- Short secrets (under 12 chars) are **automatically rejected**
- Only the length is enforced: "password1234" passes the check but is a weak phrase
- Use a mix of: uppercase, lowercase, numbers, symbols
- The minimum length is not an entropy guarantee. The public key allows offline
  verification of guesses, so use a long unique phrase rather than a short
  human-memorable one

**Remember:** The app cannot recover your secret phrase. If you lose it, all passwords are permanently lost.

### Export/Import Security Notes

- Export files contain ONLY metadata (public keys, descriptions, lengths)
- No passwords or secret phrases are ever exported
- Export files are plain JSON and are not encrypted, they hold nothing secret
- Export files are written with mode `0600` and still contain private metadata
- A QR payload carries metadata only, the secret phrase is never embedded in it
- Exported metadata is still private information: it shows which services you use
  and allows offline verification of guesses against the public key

---

## License

**[BSD 3-Clause License](https://github.com/smartlegionlab/smart-password-manager-desktop/blob/master/LICENSE)**

Copyright (©) 2026, [Alexander Suvorov](https://github.com/smartlegionlab)

---

## Support

- **Desktop Manager Issues**: [GitHub Issues](https://github.com/smartlegionlab/smart-password-manager-desktop/issues)
- **Core Library Issues**: [smartpasslib Issues](https://github.com/smartlegionlab/smartpasslib/issues)
- **Documentation**: Inline help and this README

**Note**: Always test password generation with non-essential accounts first. Implementation security depends on proper usage.

---

## Disclaimer

**By using this software, you agree to the full disclaimer terms.**

**Summary:** Software provided "AS IS" without warranty. You assume all risks.

**Full legal disclaimer:** See [DISCLAIMER.md](https://github.com/smartlegionlab/smart-password-manager-desktop/blob/master/DISCLAIMER.md)

