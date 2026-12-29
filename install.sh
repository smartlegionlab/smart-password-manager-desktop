#!/bin/bash
set -e

if [ -z "${HOME:-}" ] || [ "$HOME" = "/" ] || [ ! -d "$HOME" ]; then
    echo "HOME is not set or is not a valid directory." >&2
    exit 1
fi

REPO_URL="https://github.com/smartlegionlab/smart-password-manager-desktop.git"
APP_NAME="Smart Password Manager"
APP_ID="smart-password-manager"
INSTALL_DIR="$HOME/.local/share/$APP_ID"
VENV_DIR="$INSTALL_DIR/venv"
BIN_DIR="$HOME/.local/bin"
LAUNCHER="$BIN_DIR/$APP_ID"
APPS_DIR="$HOME/.local/share/applications"
MENU_ENTRY="$APPS_DIR/$APP_ID.desktop"
DESKTOP_FILE="$APP_ID.desktop"
USER_DATA_DIR="$HOME/.config/smart_password_manager"
USER_DATA_FILE="$USER_DATA_DIR/passwords.json"

GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
BLUE='\033[0;34m'
BOLD='\033[1m'
NC='\033[0m'

info()  { echo -e "${GREEN}==>${NC} $*"; }
warn()  { echo -e "${YELLOW}==>${NC} $*"; }
error() { echo -e "${RED}==>${NC} $*" >&2; }
step()  { echo -e "${BOLD}${BLUE}[*]${NC} $*"; }

banner() {
    echo ""
    echo -e "${BOLD}${GREEN}==============================================${NC}"
    echo -e "${BOLD}${GREEN}  $APP_NAME - Installer${NC}"
    echo -e "${BOLD}${GREEN}==============================================${NC}"
    echo ""
}

banner

echo "This installer will:"
echo "  1. Download the application source code"
echo "  2. Install it to:  $INSTALL_DIR"
echo "  3. Create a Python virtual environment and install dependencies"
echo "  4. Add the launcher $LAUNCHER"
echo "  5. Register the app in your application menu"
echo "  6. Optionally create a shortcut on your Desktop"
echo ""
echo -e "Your data will be stored separately in:"
echo -e "  ${BOLD}$USER_DATA_FILE${NC}"
echo ""

step "Checking Python..."
if ! command -v python3 >/dev/null 2>&1; then
    error "python3 is required but not installed."
    exit 1
fi
if ! python3 -c 'import sys; raise SystemExit(0 if sys.version_info >= (3, 10) else 1)'; then
    error "Python 3.10 or newer is required."
    exit 1
fi
PY_VER="$(python3 --version 2>&1)"
info "Found: $PY_VER"

step "Checking git..."
if ! command -v git >/dev/null 2>&1; then
    error "git is required but not installed."
    exit 1
fi
info "git found."

LOCAL_SOURCE=0
SOURCE_DIR="$(cd "$(dirname "$0")" 2>/dev/null && pwd || true)"
if [ -n "$SOURCE_DIR" ] && [ -f "$SOURCE_DIR/app.py" ] && [ -d "$SOURCE_DIR/smart_password_manager" ]; then
    LOCAL_SOURCE=1
    info "Using local source: $SOURCE_DIR"
else
    step "Cloning repository..."
    SOURCE_DIR="$(mktemp -d)"
    info "From: $REPO_URL"
    info "Into: $SOURCE_DIR"
    git clone --depth 1 "$REPO_URL" "$SOURCE_DIR" >/dev/null 2>&1
    info "Repository cloned."
fi

cleanup_source() {
    if [ "$LOCAL_SOURCE" = "0" ] && [ -d "$SOURCE_DIR" ]; then
        rm -rf "$SOURCE_DIR"
    fi
}
trap 'cleanup_source; error "Installation aborted"; exit 1' ERR

step "Preparing install directory..."
case "$INSTALL_DIR" in
    "$HOME/.local/share/$APP_ID") ;;
    *)
        error "Unsafe install directory: $INSTALL_DIR"
        exit 1
        ;;
esac
if [ -d "$INSTALL_DIR" ]; then
    warn "Existing install found - removing it first."
    rm -rf "$INSTALL_DIR"
fi
mkdir -p "$INSTALL_DIR"
info "Install directory: $INSTALL_DIR"

step "Copying application files..."
if [ ! -d "$SOURCE_DIR/smart_password_manager" ]; then
    error "Package directory smart_password_manager is missing."
    exit 1
fi
cp "$SOURCE_DIR/app.py" "$INSTALL_DIR/"
cp -r "$SOURCE_DIR/smart_password_manager" "$INSTALL_DIR/"
cp "$SOURCE_DIR/requirements.txt" "$INSTALL_DIR/"
if [ -d "$SOURCE_DIR/data" ]; then
    cp -r "$SOURCE_DIR/data" "$INSTALL_DIR/"
fi
for name in README.md LICENSE DISCLAIMER.md; do
    if [ -f "$SOURCE_DIR/$name" ]; then
        cp "$SOURCE_DIR/$name" "$INSTALL_DIR/"
    fi
done
find "$INSTALL_DIR" -name '__pycache__' -type d -prune -exec rm -rf {} + 2>/dev/null || true
info "Files copied."

step "Creating virtual environment..."
python3 -m venv "$VENV_DIR"
"$VENV_DIR/bin/pip" install --upgrade pip >/dev/null 2>&1
"$VENV_DIR/bin/pip" install -r "$INSTALL_DIR/requirements.txt" >/dev/null 2>&1
info "Dependencies installed."

step "Preparing icon..."
ICON_PATH="$INSTALL_DIR/data/icons/icon.png"
if [ ! -f "$ICON_PATH" ]; then
    ICON_PATH="system-run"
    warn "Project icon not found, the theme icon $ICON_PATH is used."
fi

step "Creating launcher..."
mkdir -p "$BIN_DIR"
cat > "$LAUNCHER" <<LAUNCHER_ENTRY
#!/bin/sh
cd "$INSTALL_DIR" || exit 1
exec "$VENV_DIR/bin/python" "$INSTALL_DIR/app.py" "\$@"
LAUNCHER_ENTRY
chmod +x "$LAUNCHER"
info "Launcher created: $LAUNCHER"
case ":$PATH:" in
    *":$BIN_DIR:"*) info "$BIN_DIR is in PATH" ;;
    *) warn "$BIN_DIR is not in PATH, run the app as $LAUNCHER" ;;
esac

step "Registering application menu entry..."
mkdir -p "$APPS_DIR"
cat > "$MENU_ENTRY" <<DESKTOP_ENTRY
[Desktop Entry]
Type=Application
Version=1.0
Name=$APP_NAME
Comment=Deterministic smart password manager
Exec=$LAUNCHER
Icon=$ICON_PATH
Terminal=false
Categories=Utility;Security;
StartupNotify=true
Keywords=password;manager;security;deterministic;
DESKTOP_ENTRY
chmod +x "$MENU_ENTRY"
info "Menu entry created: $MENU_ENTRY"

DESKTOP_DIR="$(xdg-user-dir DESKTOP 2>/dev/null || echo "$HOME/Desktop")"
if [ "${SPM_CREATE_DESKTOP_SHORTCUT:-0}" = "1" ] && [ -d "$DESKTOP_DIR" ]; then
    step "Creating Desktop shortcut..."
    cp "$MENU_ENTRY" "$DESKTOP_DIR/$DESKTOP_FILE"
    chmod +x "$DESKTOP_DIR/$DESKTOP_FILE"
    info "Desktop shortcut created: $DESKTOP_DIR/$DESKTOP_FILE"
else
    info "Desktop shortcut skipped. Set SPM_CREATE_DESKTOP_SHORTCUT=1 to enable."
fi

if command -v update-desktop-database >/dev/null 2>&1; then
    update-desktop-database "$APPS_DIR" >/dev/null 2>&1 || true
fi

cleanup_source

echo ""
echo -e "${BOLD}${GREEN}==============================================${NC}"
echo -e "${BOLD}${GREEN}  Installation complete${NC}"
echo -e "${BOLD}${GREEN}==============================================${NC}"
echo ""
echo "  Application:      $INSTALL_DIR"
echo "  Virtual env:      $VENV_DIR"
echo "  Launcher:         $LAUNCHER"
echo "  Menu entry:       $MENU_ENTRY"
echo "  Your data file:   $USER_DATA_FILE"
echo ""
echo "  Launch: $APP_ID"
echo "  Or:     Application menu -> \"$APP_NAME\""
echo ""
echo "  Uninstall:"
echo "  curl -fsSL https://raw.githubusercontent.com/smartlegionlab/smart-password-manager-desktop/master/uninstall.sh | bash"
echo ""
