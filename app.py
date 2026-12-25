# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
import os
import sys

from PyQt5.QtWidgets import QApplication
from PyQt5.QtGui import QFont

from smart_password_manager.ui.main_window import MainWindow
from smart_password_manager.ui.icons import app_icon
from smart_password_manager.ui.styles.theme_manager import ThemeManager


def build_stylesheet():
    c = ThemeManager.COLORS
    return f"""
        QDialog {{
            background-color: {c['bg_dark']};
        }}
        QStatusBar {{
            color: {c['text_muted']};
        }}
        QMenuBar {{
            background-color: {c['bg_panel']};
            color: {c['text_normal']};
        }}
        QMenuBar::item:selected {{
            background-color: {c['primary']};
        }}
        QMenu {{
            background-color: {c['bg_light']};
            color: {c['text_normal']};
        }}
        QMenu::item:selected {{
            background-color: {c['primary']};
        }}
        QToolTip {{
            background-color: {c['bg_light']};
            color: {c['text_normal']};
            border: 1px solid {c['border']};
        }}
        QWidget:disabled,
        QPushButton:disabled,
        QLabel:disabled {{
            color: {c['text_disabled']};
        }}
    """


def main():
    os.umask(0o077)
    app = QApplication(sys.argv)
    app.setStyle('Fusion')
    app.setApplicationName('Smart Password Manager')
    app.setWindowIcon(app_icon())

    ThemeManager.apply_global_palette(app)
    app.setFont(QFont("Segoe UI", 9))
    app.setStyleSheet(build_stylesheet())

    window = MainWindow()
    window.show()
    return app.exec_()


if __name__ == '__main__':
    sys.exit(main())
