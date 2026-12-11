# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QCheckBox, QDialog, QGroupBox, QHBoxLayout, QLabel, QMessageBox, QPushButton, QVBoxLayout,
)

from smart_password_manager.core import desktop_entry
from smart_password_manager.core.configs.desktop_entry_dialog_config import DesktopEntryDialogConfig
from smart_password_manager.ui.styles.desktop_entry_dialog_styles import DesktopEntryDialogStyles
from smart_password_manager.ui.styles.theme_manager import ThemeManager


class DesktopEntryDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.parent = parent
        self.styles = DesktopEntryDialogStyles()
        self.config = DesktopEntryDialogConfig()
        self.setWindowTitle("Desktop Shortcut")
        self.setMinimumWidth(580)
        self.setModal(True)

        self.setStyleSheet(
            ThemeManager.get_input_style() +
            ThemeManager.get_groupbox_style()
        )

        self.app_path = desktop_entry.launcher_command()
        self.icon_path = desktop_entry.icon_path()

        self.setup_ui()
        self.update_state()
        self.center_dialog()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(15)

        title_label = QLabel("Desktop Shortcut")
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title_label.setStyleSheet(self.styles.title_label_style)
        layout.addWidget(title_label)

        info_group = QGroupBox("Application Information")
        info_layout = QVBoxLayout(info_group)

        info_text = QLabel(
            f"<b>Name:</b> {desktop_entry.APP_NAME}<br>"
            f"<b>Command:</b> {self.app_path}<br>"
            f"<b>Icon:</b> {self.icon_path}<br>"
            f"<b>Menu entry:</b> {desktop_entry.menu_entry_path()}<br>"
            f"<b>Desktop entry:</b> {desktop_entry.desktop_entry_path()}"
        )
        info_text.setTextFormat(Qt.TextFormat.RichText)
        info_text.setWordWrap(True)
        info_layout.addWidget(info_text)

        layout.addWidget(info_group)

        options_group = QGroupBox("Create shortcuts in")
        options_layout = QVBoxLayout(options_group)

        self.app_menu_checkbox = QCheckBox("Application menu")
        self.app_menu_checkbox.setChecked(True)
        self.app_menu_checkbox.stateChanged.connect(self.update_state)
        options_layout.addWidget(self.app_menu_checkbox)

        self.desktop_checkbox = QCheckBox("Desktop")
        self.desktop_checkbox.setChecked(False)
        self.desktop_checkbox.stateChanged.connect(self.update_state)
        options_layout.addWidget(self.desktop_checkbox)

        layout.addWidget(options_group)

        note_label = QLabel(
            "<b>Note:</b> the menu entry appears after the desktop database refresh, "
            "a re-login is rarely needed. A desktop shortcut may require "
            "right-click -> Allow Launching on GNOME. Entries created here can be "
            "removed from this dialog; entries created by the installer are kept."
        )
        note_label.setTextFormat(Qt.TextFormat.RichText)
        note_label.setWordWrap(True)
        note_label.setStyleSheet(self.styles.note_label_style)
        layout.addWidget(note_label)

        button_layout = QHBoxLayout()

        self.create_btn = QPushButton("Create Entry")
        self.create_btn.setMinimumHeight(40)
        self.create_btn.setStyleSheet(ThemeManager.get_button_style('primary'))
        self.create_btn.clicked.connect(self.create_desktop_entry)

        self.remove_btn = QPushButton("Remove Entry")
        self.remove_btn.setMinimumHeight(40)
        self.remove_btn.setStyleSheet(ThemeManager.get_button_style('danger'))
        self.remove_btn.clicked.connect(self.remove_desktop_entry)

        self.cancel_btn = QPushButton("Close")
        self.cancel_btn.setMinimumHeight(40)
        self.cancel_btn.setStyleSheet(ThemeManager.get_button_style('secondary'))
        self.cancel_btn.clicked.connect(self.reject)

        button_layout.addWidget(self.create_btn)
        button_layout.addWidget(self.remove_btn)
        button_layout.addWidget(self.cancel_btn)
        layout.addLayout(button_layout)

    def update_state(self):
        connected = desktop_entry.is_supported()
        exists = bool(desktop_entry.existing_entries())
        self.create_btn.setEnabled(connected and (self.app_menu_checkbox.isChecked()
                                                 or self.desktop_checkbox.isChecked()))
        self.remove_btn.setEnabled(connected and exists)
        if not connected:
            self.create_btn.setToolTip("Supported on Linux only")
            self.remove_btn.setToolTip("Supported on Linux only")

    def center_dialog(self):
        if self.parent:
            x = self.parent.x() + (self.parent.width() - self.width()) // 2
            y = self.parent.y() + (self.parent.height() - self.height()) // 2
            self.move(x, y)

    def create_desktop_entry(self):
        created = []
        errors = []

        if self.app_menu_checkbox.isChecked():
            if desktop_entry.create_menu_entry():
                created.append(str(desktop_entry.menu_entry_path()))
            else:
                errors.append(f"Cannot create {desktop_entry.menu_entry_path()}")

        if self.desktop_checkbox.isChecked():
            if desktop_entry.create_desktop_entry():
                created.append(str(desktop_entry.desktop_entry_path()))
            else:
                errors.append(f"Cannot create {desktop_entry.desktop_entry_path()}")

        self.update_state()

        if created and not errors:
            QMessageBox.information(
                self,
                "Desktop Shortcut",
                "Entries created:\n" + "\n".join(created),
            )
        elif created and errors:
            QMessageBox.warning(
                self,
                "Desktop Shortcut",
                "Created:\n" + "\n".join(created) + "\n\nErrors:\n" + "\n".join(errors),
            )
        elif errors:
            QMessageBox.critical(
                self,
                "Desktop Shortcut",
                "Failed to create entries:\n" + "\n".join(errors),
            )

    def remove_desktop_entry(self):
        removed = []
        if desktop_entry.remove_menu_entry():
            removed.append(str(desktop_entry.menu_entry_path()))
        if desktop_entry.remove_desktop_entry():
            removed.append(str(desktop_entry.desktop_entry_path()))

        self.update_state()

        if removed:
            QMessageBox.information(
                self,
                "Desktop Shortcut",
                "Entries removed:\n" + "\n".join(removed) +
                "\n\nYour password metadata is not touched.",
            )
        else:
            QMessageBox.information(
                self,
                "Desktop Shortcut",
                "Nothing to remove. Entries created by install.sh are not managed here.",
            )
