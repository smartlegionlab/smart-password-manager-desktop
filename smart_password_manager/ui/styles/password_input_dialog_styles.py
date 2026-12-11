# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
from smart_password_manager.ui.styles.base_dialog_styles import BaseDialogStyle
from smart_password_manager.ui.styles.theme_manager import ThemeManager


class PasswordInputDialogStyles(BaseDialogStyle):
    secret_example_label_style = (
        f"color: {ThemeManager.COLORS['text_muted']}; font-size: 11px; font-style: italic;"
    )
    secret_warning_label_style = f"color: {ThemeManager.COLORS['error']}; font-size: 11px;"
