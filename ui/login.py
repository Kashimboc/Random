"""
ui/login.py
Login window for MatConCal.
Emits a signal with the auth result on successful login.
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QLineEdit, QPushButton, QFrame, QSizePolicy,
)
from PyQt6.QtCore import Qt, pyqtSignal, QSize
from PyQt6.QtGui import QFont, QKeyEvent

from core.auth import Auth
from ui.styles import COLOUR


class LoginWindow(QWidget):
    """
    Standalone login screen.
    Signals:
        login_successful(dict) — emitted with full auth result dict on success
    """
    login_successful = pyqtSignal(dict)

    def __init__(self):
        super().__init__()
        self.auth = Auth()
        self.auth.setup_default_admin()
        self._build_ui()

    # ------------------------------------------------------------------
    # UI CONSTRUCTION
    # ------------------------------------------------------------------

    def _build_ui(self):
        self.setWindowTitle("MatConCal — Login")
        self.setMinimumSize(QSize(420, 520))
        self.setFixedSize(QSize(420, 520))

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        # ── Top accent bar ────────────────────────────────────────────
        accent_bar = QFrame()
        accent_bar.setFixedHeight(5)
        accent_bar.setStyleSheet(f"background-color: {COLOUR['accent']};")
        root.addWidget(accent_bar)

        # ── Card container ────────────────────────────────────────────
        card = QFrame()
        card.setStyleSheet(f"""
            QFrame {{
                background-color: {COLOUR['bg_panel']};
            }}
        """)
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(48, 40, 48, 40)
        card_layout.setSpacing(0)

        # Logo / brand block
        brand_label = QLabel("MatConCal")
        brand_label.setFont(QFont("Segoe UI", 26, QFont.Weight.Bold))
        brand_label.setStyleSheet(f"color: {COLOUR['text_primary']}; letter-spacing: 2px;")
        brand_label.setAlignment(Qt.AlignmentFlag.AlignLeft)

        tagline = QLabel("ZAMEFA Material Consumption Calculator")
        tagline.setStyleSheet(f"color: {COLOUR['text_secondary']}; font-size: 12px;")
        tagline.setAlignment(Qt.AlignmentFlag.AlignLeft)

        divider = QFrame()
        divider.setFrameShape(QFrame.Shape.HLine)
        divider.setStyleSheet(f"color: {COLOUR['border']}; margin: 20px 0 28px 0;")

        card_layout.addWidget(brand_label)
        card_layout.addSpacing(4)
        card_layout.addWidget(tagline)
        card_layout.addWidget(divider)

        # Username
        user_label = QLabel("USERNAME")
        user_label.setStyleSheet(f"""
            color: {COLOUR['text_secondary']};
            font-size: 11px;
            font-weight: 600;
            letter-spacing: 1px;
        """)
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Enter username")
        self.username_input.setFixedHeight(40)
        self.username_input.returnPressed.connect(self._on_login)

        card_layout.addWidget(user_label)
        card_layout.addSpacing(6)
        card_layout.addWidget(self.username_input)
        card_layout.addSpacing(18)

        # Password
        pass_label = QLabel("PASSWORD")
        pass_label.setStyleSheet(f"""
            color: {COLOUR['text_secondary']};
            font-size: 11px;
            font-weight: 600;
            letter-spacing: 1px;
        """)
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Enter password")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_input.setFixedHeight(40)
        self.password_input.returnPressed.connect(self._on_login)

        card_layout.addWidget(pass_label)
        card_layout.addSpacing(6)
        card_layout.addWidget(self.password_input)
        card_layout.addSpacing(28)

        # Login button
        self.login_btn = QPushButton("SIGN IN")
        self.login_btn.setFixedHeight(44)
        self.login_btn.setFont(QFont("Segoe UI", 13, QFont.Weight.Bold))
        self.login_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {COLOUR['accent']};
                color: #FFFFFF;
                border: none;
                border-radius: 4px;
                letter-spacing: 1.5px;
            }}
            QPushButton:hover {{
                background-color: {COLOUR['accent_glow']};
            }}
            QPushButton:pressed {{
                background-color: {COLOUR['accent_dim']};
            }}
        """)
        self.login_btn.clicked.connect(self._on_login)
        card_layout.addWidget(self.login_btn)
        card_layout.addSpacing(14)

        # Status / error message
        self.status_label = QLabel("")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.status_label.setWordWrap(True)
        self.status_label.setFixedHeight(32)
        self.status_label.setStyleSheet("font-size: 12px; color: transparent;")
        card_layout.addWidget(self.status_label)

        card_layout.addStretch()

        # Footer
        footer = QLabel("ZAMEFA — Die Shop Production Engineering")
        footer.setAlignment(Qt.AlignmentFlag.AlignCenter)
        footer.setStyleSheet(f"color: {COLOUR['text_disabled']}; font-size: 11px;")
        card_layout.addWidget(footer)

        root.addWidget(card)
        self.username_input.setFocus()

    # ------------------------------------------------------------------
    # ACTIONS
    # ------------------------------------------------------------------

    def _on_login(self):
        username = self.username_input.text().strip()
        password = self.password_input.text()

        if not username or not password:
            self._show_error("Please enter both username and password.")
            return

        self.login_btn.setEnabled(False)
        self.login_btn.setText("SIGNING IN...")

        result = self.auth.login(username, password)

        self.login_btn.setEnabled(True)
        self.login_btn.setText("SIGN IN")

        if result["success"]:
            self._show_status("Login successful.", error=False)
            self.login_successful.emit(result)
        else:
            self._show_error(result["message"])
            self.password_input.clear()
            self.password_input.setFocus()

    def _show_error(self, msg: str):
        self.status_label.setText(msg)
        self.status_label.setStyleSheet(f"font-size: 12px; color: {COLOUR['error']};")

    def _show_status(self, msg: str, error: bool = False):
        colour = COLOUR["error"] if error else COLOUR["success"]
        self.status_label.setText(msg)
        self.status_label.setStyleSheet(f"font-size: 12px; color: {colour};")