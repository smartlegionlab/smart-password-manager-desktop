# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
from smart_password_manager.ui.styles.base_dialog_styles import BaseDialogStyle
from smart_password_manager.ui.styles.theme_manager import ThemeManager


class PasswordDisplayDialogStyles(BaseDialogStyle):

    note_style = f"color: {ThemeManager.COLORS['text_muted']};"
    copy_button_style = (
        f"background-color: {ThemeManager.COLORS['copy_success']};"
        f" color: {ThemeManager.COLORS['bg_header']};"
    )
