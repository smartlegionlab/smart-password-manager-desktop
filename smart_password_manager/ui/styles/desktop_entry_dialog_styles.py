# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
from smart_password_manager.ui.styles.base_dialog_styles import BaseDialogStyle
from smart_password_manager.ui.styles.theme_manager import ThemeManager


class DesktopEntryDialogStyles(BaseDialogStyle):

    title_label_style = f"color: {ThemeManager.COLORS['primary']}; margin: 10px;"
    note_label_style = (
        f"color: {ThemeManager.COLORS['accent_blue']};"
        f" background-color: {ThemeManager.COLORS['bg_light']};"
        f" padding: 8px; border-radius: 5px;"
    )
