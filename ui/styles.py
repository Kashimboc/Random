"""
ui/styles.py
Dark industrial theme for MatConCal — ZAMEFA factory floor aesthetic.
High contrast, readable at a glance, copper accent throughout.
"""

# ---------------------------------------------------------------------------
# Colour palette — all UI code references these constants, never raw hex
# ---------------------------------------------------------------------------
COLOUR = {
    # Backgrounds
    "bg_deep":      "#0D0F12",   # main window background
    "bg_panel":     "#141720",   # sidebar / panel background
    "bg_card":      "#1C2030",   # cards, group boxes
    "bg_input":     "#111318",   # input fields
    "bg_hover":     "#252A3A",   # hover state
    "bg_selected":  "#1A2744",   # selected row / active nav item

    # ZAMEFA brand accent — copper-orange
    "accent":       "#D4621A",   # primary copper accent
    "accent_dim":   "#A04B12",   # muted accent (pressed states)
    "accent_glow":  "#E87A30",   # bright hover accent

    # Status
    "success":      "#2ECC71",
    "warning":      "#F39C12",
    "error":        "#E74C3C",
    "info":         "#3498DB",

    # Text
    "text_primary":   "#E8EAF0",
    "text_secondary": "#8B93A8",
    "text_disabled":  "#4A5068",
    "text_accent":    "#D4621A",

    # Borders
    "border":       "#252A3A",
    "border_focus": "#D4621A",

    # Scrollbars
    "scrollbar_bg":     "#141720",
    "scrollbar_handle": "#3A4060",
    "scrollbar_hover":  "#D4621A",
}

# ---------------------------------------------------------------------------
# Global stylesheet — applied once at app startup via app.setStyleSheet()
# ---------------------------------------------------------------------------
GLOBAL_STYLESHEET = f"""
/* ── Base ─────────────────────────────────────────────────────────── */
QWidget {{
    background-color: {COLOUR['bg_deep']};
    color: {COLOUR['text_primary']};
    font-family: "Segoe UI", "Consolas", monospace;
    font-size: 13px;
    border: none;
    outline: none;
}}

/* ── Main Window ─────────────────────────────────────────────────── */
QMainWindow {{
    background-color: {COLOUR['bg_deep']};
}}

/* ── Buttons ─────────────────────────────────────────────────────── */
QPushButton {{
    background-color: {COLOUR['accent']};
    color: #FFFFFF;
    border: none;
    border-radius: 4px;
    padding: 8px 18px;
    font-weight: 600;
    font-size: 13px;
    letter-spacing: 0.5px;
}}
QPushButton:hover {{
    background-color: {COLOUR['accent_glow']};
}}
QPushButton:pressed {{
    background-color: {COLOUR['accent_dim']};
}}
QPushButton:disabled {{
    background-color: {COLOUR['bg_card']};
    color: {COLOUR['text_disabled']};
}}

QPushButton#secondary {{
    background-color: {COLOUR['bg_card']};
    color: {COLOUR['text_primary']};
    border: 1px solid {COLOUR['border']};
}}
QPushButton#secondary:hover {{
    background-color: {COLOUR['bg_hover']};
    border-color: {COLOUR['accent']};
}}

QPushButton#danger {{
    background-color: {COLOUR['error']};
    color: #FFFFFF;
}}
QPushButton#danger:hover {{
    background-color: #C0392B;
}}

/* ── Inputs ──────────────────────────────────────────────────────── */
QLineEdit, QTextEdit, QPlainTextEdit, QSpinBox, QDoubleSpinBox {{
    background-color: {COLOUR['bg_input']};
    color: {COLOUR['text_primary']};
    border: 1px solid {COLOUR['border']};
    border-radius: 4px;
    padding: 6px 10px;
    font-size: 13px;
    selection-background-color: {COLOUR['accent']};
}}
QLineEdit:focus, QTextEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus {{
    border-color: {COLOUR['border_focus']};
}}
QLineEdit::placeholder {{
    color: {COLOUR['text_disabled']};
}}

/* ── ComboBox ────────────────────────────────────────────────────── */
QComboBox {{
    background-color: {COLOUR['bg_input']};
    color: {COLOUR['text_primary']};
    border: 1px solid {COLOUR['border']};
    border-radius: 4px;
    padding: 6px 10px;
    min-width: 120px;
}}
QComboBox:focus {{
    border-color: {COLOUR['border_focus']};
}}
QComboBox::drop-down {{
    border: none;
    width: 24px;
}}
QComboBox::down-arrow {{
    image: none;
    border-left: 5px solid transparent;
    border-right: 5px solid transparent;
    border-top: 6px solid {COLOUR['text_secondary']};
    margin-right: 6px;
}}
QComboBox QAbstractItemView {{
    background-color: {COLOUR['bg_card']};
    color: {COLOUR['text_primary']};
    border: 1px solid {COLOUR['border']};
    selection-background-color: {COLOUR['bg_selected']};
    outline: none;
    padding: 4px;
}}

/* ── Labels ──────────────────────────────────────────────────────── */
QLabel {{
    color: {COLOUR['text_primary']};
    background: transparent;
}}
QLabel#heading {{
    font-size: 20px;
    font-weight: 700;
    color: {COLOUR['text_primary']};
    letter-spacing: 1px;
}}
QLabel#subheading {{
    font-size: 14px;
    color: {COLOUR['text_secondary']};
}}
QLabel#accent {{
    color: {COLOUR['accent']};
    font-weight: 600;
}}
QLabel#success {{
    color: {COLOUR['success']};
    font-weight: 600;
}}
QLabel#error {{
    color: {COLOUR['error']};
    font-weight: 600;
}}

/* ── Tab Widget ──────────────────────────────────────────────────── */
QTabWidget::pane {{
    border: 1px solid {COLOUR['border']};
    background-color: {COLOUR['bg_panel']};
    border-radius: 4px;
}}
QTabBar::tab {{
    background-color: {COLOUR['bg_panel']};
    color: {COLOUR['text_secondary']};
    border: 1px solid {COLOUR['border']};
    border-bottom: none;
    padding: 8px 20px;
    margin-right: 2px;
    border-top-left-radius: 4px;
    border-top-right-radius: 4px;
    font-size: 13px;
}}
QTabBar::tab:selected {{
    background-color: {COLOUR['bg_card']};
    color: {COLOUR['text_primary']};
    border-bottom-color: {COLOUR['bg_card']};
    font-weight: 600;
}}
QTabBar::tab:hover:!selected {{
    background-color: {COLOUR['bg_hover']};
    color: {COLOUR['text_primary']};
}}

/* ── Table ───────────────────────────────────────────────────────── */
QTableWidget, QTableView {{
    background-color: {COLOUR['bg_panel']};
    gridline-color: {COLOUR['border']};
    color: {COLOUR['text_primary']};
    border: 1px solid {COLOUR['border']};
    border-radius: 4px;
    selection-background-color: {COLOUR['bg_selected']};
    selection-color: {COLOUR['text_primary']};
    alternate-background-color: {COLOUR['bg_card']};
}}
QTableWidget::item:hover {{
    background-color: {COLOUR['bg_hover']};
}}
QHeaderView::section {{
    background-color: {COLOUR['bg_card']};
    color: {COLOUR['text_secondary']};
    border: none;
    border-right: 1px solid {COLOUR['border']};
    border-bottom: 1px solid {COLOUR['border']};
    padding: 8px 12px;
    font-weight: 600;
    font-size: 12px;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}}

/* ── Group Box ───────────────────────────────────────────────────── */
QGroupBox {{
    background-color: {COLOUR['bg_card']};
    border: 1px solid {COLOUR['border']};
    border-radius: 6px;
    margin-top: 14px;
    padding: 12px;
    font-weight: 600;
    font-size: 12px;
    color: {COLOUR['text_secondary']};
    text-transform: uppercase;
    letter-spacing: 0.5px;
}}
QGroupBox::title {{
    subcontrol-origin: margin;
    subcontrol-position: top left;
    left: 12px;
    padding: 0 6px;
    color: {COLOUR['text_secondary']};
}}

/* ── Scrollbars ──────────────────────────────────────────────────── */
QScrollBar:vertical {{
    background: {COLOUR['scrollbar_bg']};
    width: 8px;
    border-radius: 4px;
}}
QScrollBar::handle:vertical {{
    background: {COLOUR['scrollbar_handle']};
    border-radius: 4px;
    min-height: 20px;
}}
QScrollBar::handle:vertical:hover {{
    background: {COLOUR['scrollbar_hover']};
}}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
    height: 0px;
}}
QScrollBar:horizontal {{
    background: {COLOUR['scrollbar_bg']};
    height: 8px;
    border-radius: 4px;
}}
QScrollBar::handle:horizontal {{
    background: {COLOUR['scrollbar_handle']};
    border-radius: 4px;
    min-width: 20px;
}}
QScrollBar::handle:horizontal:hover {{
    background: {COLOUR['scrollbar_hover']};
}}
QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {{
    width: 0px;
}}

/* ── Status Bar ──────────────────────────────────────────────────── */
QStatusBar {{
    background-color: {COLOUR['bg_panel']};
    color: {COLOUR['text_secondary']};
    border-top: 1px solid {COLOUR['border']};
    font-size: 12px;
    padding: 2px 8px;
}}

/* ── Menu Bar ────────────────────────────────────────────────────── */
QMenuBar {{
    background-color: {COLOUR['bg_panel']};
    color: {COLOUR['text_primary']};
    border-bottom: 1px solid {COLOUR['border']};
    padding: 2px;
}}
QMenuBar::item:selected {{
    background-color: {COLOUR['bg_hover']};
    border-radius: 3px;
}}
QMenu {{
    background-color: {COLOUR['bg_card']};
    color: {COLOUR['text_primary']};
    border: 1px solid {COLOUR['border']};
    padding: 4px;
}}
QMenu::item:selected {{
    background-color: {COLOUR['bg_selected']};
}}
QMenu::separator {{
    height: 1px;
    background: {COLOUR['border']};
    margin: 4px 0;
}}

/* ── Splitter ────────────────────────────────────────────────────── */
QSplitter::handle {{
    background-color: {COLOUR['border']};
}}
QSplitter::handle:hover {{
    background-color: {COLOUR['accent']};
}}

/* ── Tool Tip ────────────────────────────────────────────────────── */
QToolTip {{
    background-color: {COLOUR['bg_card']};
    color: {COLOUR['text_primary']};
    border: 1px solid {COLOUR['border']};
    padding: 4px 8px;
    border-radius: 3px;
    font-size: 12px;
}}

/* ── Message Box ─────────────────────────────────────────────────── */
QMessageBox {{
    background-color: {COLOUR['bg_card']};
    color: {COLOUR['text_primary']};
}}
QMessageBox QPushButton {{
    min-width: 80px;
}}

/* ── Progress Bar ────────────────────────────────────────────────── */
QProgressBar {{
    background-color: {COLOUR['bg_input']};
    border: 1px solid {COLOUR['border']};
    border-radius: 4px;
    text-align: center;
    color: {COLOUR['text_primary']};
    font-size: 12px;
}}
QProgressBar::chunk {{
    background-color: {COLOUR['accent']};
    border-radius: 3px;
}}

/* ── Checkbox & Radio ────────────────────────────────────────────── */
QCheckBox, QRadioButton {{
    color: {COLOUR['text_primary']};
    spacing: 8px;
}}
QCheckBox::indicator, QRadioButton::indicator {{
    width: 16px;
    height: 16px;
    border: 2px solid {COLOUR['border']};
    border-radius: 3px;
    background-color: {COLOUR['bg_input']};
}}
QCheckBox::indicator:checked {{
    background-color: {COLOUR['accent']};
    border-color: {COLOUR['accent']};
}}
QRadioButton::indicator {{
    border-radius: 8px;
}}
QRadioButton::indicator:checked {{
    background-color: {COLOUR['accent']};
    border-color: {COLOUR['accent']};
}}
"""


def apply_theme(app) -> None:
    """Call this once in main.py: apply_theme(app)"""
    app.setStyleSheet(GLOBAL_STYLESHEET)


def status_colour(status: str) -> str:
    """Return hex colour string for a status keyword."""
    mapping = {
        "success": COLOUR["success"],
        "warning": COLOUR["warning"],
        "error":   COLOUR["error"],
        "info":    COLOUR["info"],
    }
    return mapping.get(status.lower(), COLOUR["text_primary"])