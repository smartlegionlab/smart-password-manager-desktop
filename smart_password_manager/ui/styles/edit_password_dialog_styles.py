# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
from smart_password_manager.ui.styles.base_dialog_styles import BaseDialogStyle
from smart_password_manager.ui.styles.theme_manager import ThemeManager


class EditPasswordDialogStyles(BaseDialogStyle):

    length_warning_style = f"color: {ThemeManager.COLORS['warning']}; font-style: italic;"
    note_style = f"color: {ThemeManager.COLORS['text_muted']};"
