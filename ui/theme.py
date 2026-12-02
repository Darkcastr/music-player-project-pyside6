from PySide6.QtWidgets import QApplication

DARK = {
    "bg": "#121212", "surface": "#1c1c1f", "surface_alt": "#2a2a2f",
    "text": "#ececf0", "muted": "#9a9aa5", "accent": "#6c4cff",
    "accent_text": "#ffffff", "border": "#33333a",
}

LIGHT = {
    "bg": "#f5f5f8", "surface": "#ffffff", "surface_alt": "#ebebf0",
    "text": "#1c1c1f", "muted": "#6b6b75", "accent": "#6c4cff",
    "accent_text": "#ffffff", "border": "#d8d8e0",
}


def build_stylesheet(c):
    return f"""
    QWidget {{
        background-color: {c['bg']};
        color: {c['text']};
        font-size: 13px;
    }}
    QLineEdit {{
        background-color: {c['surface']};
        border: 1px solid {c['border']};
        border-radius: 6px;
        padding: 6px 8px;
    }}
    QLineEdit:focus {{ border-color: {c['accent']}; }}
    QPushButton {{
        background-color: {c['surface_alt']};
        border: 1px solid {c['border']};
        border-radius: 6px;
        padding: 6px 12px;
    }}
    QPushButton:hover {{ border-color: {c['accent']}; }}
    QPushButton:checked {{
        background-color: {c['accent']};
        color: {c['accent_text']};
        border-color: {c['accent']};
    }}
    QPushButton#primary {{
        background-color: {c['accent']};
        color: {c['accent_text']};
        border: none;
        border-radius: 20px;
        min-width: 40px;
        min-height: 40px;
        padding: 0px;
    }}
    QListWidget {{
        background-color: {c['surface']};
        border: 1px solid {c['border']};
        border-radius: 8px;
        padding: 4px;
        outline: none;
    }}
    QListWidget::item {{ padding: 7px 8px; border-radius: 4px; }}
    QListWidget::item:hover:!selected {{ background-color: {c['surface_alt']}; }}
    QListWidget::item:selected {{
        background-color: {c['accent']};
        color: {c['accent_text']};
    }}
    QSlider::groove:horizontal {{
        height: 6px;
        background-color: {c['surface_alt']};
        border-radius: 3px;
    }}
    QSlider::sub-page:horizontal {{
        background-color: {c['accent']};
        border-radius: 3px;
    }}
    QSlider::handle:horizontal {{
        width: 14px;
        height: 14px;
        margin: -4px 0;
        border-radius: 7px;
        background-color: {c['text']};
    }}
    QLabel#title {{ font-size: 18px; font-weight: bold; }}
    QLabel#nowPlaying {{ font-size: 16px; font-weight: bold; }}
    QLabel#sectionTitle {{ color: {c['muted']}; font-weight: bold; }}
    QLabel#muted {{ color: {c['muted']}; }}
    """


def apply_theme(name):
    colors = DARK if name == "dark" else LIGHT
    QApplication.instance().setStyleSheet(build_stylesheet(colors))