# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
from smart_password_manager.ui.styles.base_dialog_styles import BaseDialogStyle
from smart_password_manager.ui.styles.theme_manager import ThemeManager


class ExportImportDialogStyles(BaseDialogStyle):

    instruction_style = f"color: {ThemeManager.COLORS['text_muted']}; padding: 5px;"
    file_path_label_style = f"color: {ThemeManager.COLORS['text_muted']}; font-style: italic;"
    file_path_label_new_style = f"color: {ThemeManager.COLORS['primary']};"
    warning_style = (
        f"color: {ThemeManager.COLORS['warning']};"
        f" background-color: {ThemeManager.COLORS['error_bg']};"
        f" padding: 8px; border-radius: 4px;"
    )
