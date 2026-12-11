# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
from PyQt5.QtGui import QPalette, QColor


class ThemeManager:

    COLORS = {
        'primary': '#2f8fd8',
        'primary_hover': '#3fa2ec',
        'primary_dark': '#1f6aa8',

        'success': '#2a8f5e',
        'success_hover': '#34a56e',
        'warning': '#ffc107',
        'warning_hover': '#e0aa04',
        'danger': '#dc3545',
        'danger_hover': '#c82333',
        'info': '#17a2b8',
        'info_hover': '#138496',
        'secondary': '#6c757d',
        'secondary_hover': '#7d848b',

        'bg_dark': '#14171b',
        'bg_medium': '#1c1f24',
        'bg_light': '#24262c',
        'bg_input': '#20242a',
        'bg_panel': '#181b20',
        'bg_header': '#0e1116',

        'text_normal': '#e8eaed',
        'text_muted': '#7f8794',
        'text_disabled': '#5a606b',
        'text_dark': '#14171b',

        'border': '#2f343d',
        'border_light': '#3a4048',

        'error': '#e05c5c',
        'error_bg': '#3a2a1a',
        'copy_success': '#2a8f5e',

        'accent_blue': '#4ea1ff',
        'accent_green': '#4ee09c',
        'accent_yellow': '#ffd166',
        'accent_purple': '#b07ce8',
    }

    @classmethod
    def apply_global_palette(cls, app):
        palette = QPalette()

        palette.setColor(QPalette.Window, QColor(cls.COLORS['bg_dark']))
        palette.setColor(QPalette.WindowText, QColor(cls.COLORS['text_normal']))
        palette.setColor(QPalette.Base, QColor(cls.COLORS['bg_medium']))
        palette.setColor(QPalette.AlternateBase, QColor(cls.COLORS['bg_light']))

        palette.setColor(QPalette.ToolTipBase, QColor(cls.COLORS['bg_light']))
        palette.setColor(QPalette.ToolTipText, QColor(cls.COLORS['text_normal']))

        palette.setColor(QPalette.Text, QColor(cls.COLORS['text_normal']))
        palette.setColor(QPalette.Disabled, QPalette.Text, QColor(cls.COLORS['text_disabled']))

        palette.setColor(QPalette.Button, QColor(cls.COLORS['bg_light']))
        palette.setColor(QPalette.ButtonText, QColor(cls.COLORS['text_normal']))
        palette.setColor(QPalette.Disabled, QPalette.ButtonText, QColor(cls.COLORS['text_disabled']))

        palette.setColor(QPalette.Highlight, QColor(cls.COLORS['primary']))
        palette.setColor(QPalette.HighlightedText, QColor(cls.COLORS['text_normal']))
        palette.setColor(QPalette.BrightText, QColor(cls.COLORS['accent_yellow']))

        palette.setColor(QPalette.Link, QColor(cls.COLORS['accent_blue']))

        app.setPalette(palette)

    @classmethod
    def get_button_style(cls, button_type='primary'):
        base_style = """
            QPushButton {
                font-weight: bold;
                border-radius: 5px;
                padding: 8px 16px;
                min-height: 20px;
            }
        """

        button_styles = {
            'primary': f"""
                QPushButton {{
                    background-color: {cls.COLORS['primary']};
                    color: {cls.COLORS['bg_header']};
                }}
                QPushButton:hover {{
                    background-color: {cls.COLORS['primary_hover']};
                }}
                QPushButton:pressed {{
                    background-color: {cls.COLORS['primary']};
                }}
                QPushButton:disabled {{
                    background-color: {cls.COLORS['secondary']};
                    color: {cls.COLORS['text_disabled']};
                }}
            """,
            'success': f"""
                QPushButton {{
                    background-color: {cls.COLORS['success']};
                    color: {cls.COLORS['bg_header']};
                }}
                QPushButton:hover {{ background-color: {cls.COLORS['success_hover']}; }}
                QPushButton:pressed {{ background-color: {cls.COLORS['success']}; }}
                QPushButton:disabled {{
                    background-color: {cls.COLORS['secondary']};
                    color: {cls.COLORS['text_disabled']};
                }}
            """,
            'warning': f"""
                QPushButton {{
                    background-color: {cls.COLORS['warning']};
                    color: {cls.COLORS['bg_header']};
                }}
                QPushButton:hover {{ background-color: {cls.COLORS['warning_hover']}; }}
                QPushButton:pressed {{ background-color: {cls.COLORS['warning']}; }}
                QPushButton:disabled {{
                    background-color: {cls.COLORS['secondary']};
                    color: {cls.COLORS['text_disabled']};
                }}
            """,
            'danger': f"""
                QPushButton {{
                    background-color: {cls.COLORS['danger']};
                    color: {cls.COLORS['text_normal']};
                }}
                QPushButton:hover {{ background-color: {cls.COLORS['danger_hover']}; }}
                QPushButton:pressed {{ background-color: {cls.COLORS['danger']}; }}
                QPushButton:disabled {{
                    background-color: {cls.COLORS['secondary']};
                    color: {cls.COLORS['text_disabled']};
                }}
            """,
            'info': f"""
                QPushButton {{
                    background-color: {cls.COLORS['info']};
                    color: {cls.COLORS['bg_header']};
                }}
                QPushButton:hover {{ background-color: {cls.COLORS['info_hover']}; }}
                QPushButton:pressed {{ background-color: {cls.COLORS['info']}; }}
                QPushButton:disabled {{
                    background-color: {cls.COLORS['secondary']};
                    color: {cls.COLORS['text_disabled']};
                }}
            """,
            'secondary': f"""
                QPushButton {{
                    background-color: {cls.COLORS['secondary']};
                    color: {cls.COLORS['text_normal']};
                }}
                QPushButton:hover {{ background-color: {cls.COLORS['secondary_hover']}; }}
                QPushButton:pressed {{ background-color: {cls.COLORS['secondary']}; }}
                QPushButton:disabled {{
                    background-color: {cls.COLORS['secondary']};
                    color: {cls.COLORS['text_disabled']};
                }}
            """,
        }

        style = button_styles.get(button_type, button_styles['primary'])
        return base_style + style

    @classmethod
    def get_button_text_color(cls):
        return cls.COLORS['bg_header']

    @classmethod
    def get_input_style(cls):
        return f"""
            QLineEdit, QTextEdit {{
                background-color: {cls.COLORS['bg_input']};
                color: {cls.COLORS['text_normal']};
                border: 1px solid {cls.COLORS['border']};
                border-radius: 4px;
                padding: 5px;
            }}
            QLineEdit:focus, QTextEdit:focus {{
                border-color: {cls.COLORS['primary']};
            }}
            QLineEdit:disabled, QTextEdit:disabled {{
                background-color: {cls.COLORS['bg_light']};
                color: {cls.COLORS['text_disabled']};
            }}
            QLineEdit::placeholder, QTextEdit::placeholder {{
                color: {cls.COLORS['text_muted']};
            }}
        """

    @classmethod
    def get_groupbox_style(cls):
        return f"""
            QGroupBox {{
                font-weight: bold;
                border: 1px solid {cls.COLORS['border']};
                border-radius: 5px;
                margin-top: 10px;
                padding-top: 10px;
            }}
            QGroupBox::title {{
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
                color: {cls.COLORS['primary']};
            }}
            QGroupBox:disabled {{
                color: {cls.COLORS['text_disabled']};
            }}
        """

    @classmethod
    def get_table_style(cls):
        return f"""
            QTableWidget {{
                background-color: {cls.COLORS['bg_medium']};
                gridline-color: {cls.COLORS['border']};
            }}
            QHeaderView::section {{
                background-color: {cls.COLORS['bg_light']};
                padding: 8px;
                border: 1px solid {cls.COLORS['border']};
                font-weight: bold;
            }}
            QTableWidget::item:selected {{
                background-color: {cls.COLORS['primary']};
                color: {cls.COLORS['text_normal']};
            }}
        """

    @classmethod
    def get_scroll_area_style(cls):
        return f"""
            QScrollArea {{
                border: none;
                background-color: transparent;
            }}
            QScrollBar:vertical {{
                background-color: {cls.COLORS['bg_light']};
                width: 12px;
                border-radius: 6px;
            }}
            QScrollBar::handle:vertical {{
                background-color: {cls.COLORS['primary']};
                border-radius: 6px;
                min-height: 20px;
            }}
            QScrollBar::handle:vertical:hover {{
                background-color: {cls.COLORS['primary_hover']};
            }}
        """

    @classmethod
    def get_label_style(cls, label_type='normal'):
        styles = {
            'normal': f"color: {cls.COLORS['text_normal']};",
            'muted': f"color: {cls.COLORS['text_muted']};",
            'error': f"color: {cls.COLORS['error']};",
            'warning': f"color: {cls.COLORS['warning']};",
            'success': f"color: {cls.COLORS['success']};",
            'title': f"color: {cls.COLORS['primary']}; font-size: 14px; font-weight: bold;",
        }
        return styles.get(label_type, styles['normal'])
