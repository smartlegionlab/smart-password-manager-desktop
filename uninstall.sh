#!/bin/bash
set -e

if [ -z "${HOME:-}" ] || [ "$HOME" = "/" ] || [ ! -d "$HOME" ]; then
    echo "HOME is not set or is not a valid directory." >&2
    exit 1
fi

APP_NAME="Smart Password Manager"
APP_ID="smart-password-manager"
INSTALL_DIR="$HOME/.local/share/$APP_ID"
LAUNCHER="$HOME/.local/bin/$APP_ID"
APPS_DIR="$HOME/.local/share/applications"
MENU_ENTRY="$APPS_DIR/$APP_ID.desktop"
DESKTOP_FILE="$APP_ID.desktop"
USER_DATA_DIR="$HOME/.config/smart_password_manager"
USER_DATA_FILE="$USER_DATA_DIR/passwords.json"
PURGE="${1:-}"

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

echo ""
echo -e "${BOLD}${RED}==============================================${NC}"
echo -e "${BOLD}${RED}  $APP_NAME - Uninstaller${NC}"
echo -e "${BOLD}${RED}==============================================${NC}"
echo ""

DESKTOP_DIR="$(xdg-user-dir DESKTOP 2>/dev/null || echo "$HOME/Desktop")"

echo "Will remove:"
echo "  - Application:      $INSTALL_DIR"
echo "  - Launcher:         $LAUNCHER"
echo "  - Menu entry:       $MENU_ENTRY"
echo "  - Desktop shortcut: $DESKTOP_DIR/$DESKTOP_FILE"
echo ""
echo -e "${BOLD}${GREEN}Your password metadata is NOT touched.${NC}"
echo "  $USER_DATA_FILE"
echo ""

step "Stopping running instances..."
ps -eo pid=,args= 2>/dev/null | awk -v t="$INSTALL_DIR/app.py" 'index($0, t) {print $1}' | while read -r pid; do
    [ -n "$pid" ] || continue
    kill "$pid" 2>/dev/null || true
done

step "Removing application files..."
case "$INSTALL_DIR" in
    "$HOME/.local/share/$APP_ID") ;;
    *)
        error "Unsafe install directory: $INSTALL_DIR"
        exit 1
        ;;
esac
if [ -d "$INSTALL_DIR" ]; then
    rm -rf "$INSTALL_DIR"
    info "Removed: $INSTALL_DIR"
else
    warn "Not found: $INSTALL_DIR"
fi

step "Removing launcher..."
if [ -f "$LAUNCHER" ]; then
    rm -f "$LAUNCHER"
    info "Removed: $LAUNCHER"
else
    warn "Not found: $LAUNCHER"
fi

step "Removing menu entry..."
if [ -f "$MENU_ENTRY" ]; then
    rm -f "$MENU_ENTRY"
    info "Removed: $MENU_ENTRY"
else
    warn "Not found: $MENU_ENTRY"
fi

step "Removing Desktop shortcut..."
if [ -f "$DESKTOP_DIR/$DESKTOP_FILE" ]; then
    rm -f "$DESKTOP_DIR/$DESKTOP_FILE"
    info "Removed: $DESKTOP_DIR/$DESKTOP_FILE"
else
    warn "Not found: $DESKTOP_DIR/$DESKTOP_FILE"
fi

if [ "$PURGE" = "--purge" ]; then
    step "Removing user data (--purge)..."
    rm -rf "$USER_DATA_DIR"
    info "Removed: $USER_DATA_DIR"
fi

if command -v update-desktop-database >/dev/null 2>&1; then
    update-desktop-database "$APPS_DIR" >/dev/null 2>&1 || true
fi

echo ""
info "Uninstallation complete."
if [ "$PURGE" != "--purge" ]; then
    echo "  Your data remains in: $USER_DATA_DIR"
    echo "  Run with --purge to remove it as well."
fi
echo ""
