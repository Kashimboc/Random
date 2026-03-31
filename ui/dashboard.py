"""
ui/dashboard.py
Main dashboard window for MatConCal.
Hosts the tab bar: Calculator | History | Admin (admin/engineer only)
Receives the auth result dict from LoginWindow via signal.
"""

from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QTabWidget, QStatusBar, QFrame,
    QSizePolicy,
)
from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QFont

from ui.styles import COLOUR


class DashboardWindow(QMainWindow):
    """
    Main application window. Instantiate with the auth result dict:
        DashboardWindow(auth_result)
    where auth_result = {user_id, username, role, token}
    """

    def __init__(self, auth_result: dict):
        super().__init__()
        self.user_id   = auth_result["user_id"]
        self.username  = auth_result["username"]
        self.role      = auth_result["role"]
        self.token     = auth_result["token"]

        self.setWindowTitle("MatConCal — ZAMEFA Material Consumption Calculator")
        self.setMinimumSize(QSize(1100, 720))
        self.resize(1200, 800)

        self._build_ui()
        self._apply_role_visibility()

    # ------------------------------------------------------------------
    # UI CONSTRUCTION
    # ------------------------------------------------------------------

    def _build_ui(self):
        # Central widget
        central = QWidget()
        self.setCentralWidget(central)
        root = QVBoxLayout(central)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        # ── Top accent bar ────────────────────────────────────────────
        accent_bar = QFrame()
        accent_bar.setFixedHeight(4)
        accent_bar.setStyleSheet(f"background-color: {COLOUR['accent']};")
        root.addWidget(accent_bar)

        # ── Header bar ────────────────────────────────────────────────
        header = self._build_header()
        root.addWidget(header)

        # ── Tab widget ────────────────────────────────────────────────
        self.tabs = QTabWidget()
        self.tabs.setDocumentMode(True)
        self.tabs.setStyleSheet(f"""
            QTabWidget::pane {{
                border: none;
                background-color: {COLOUR['bg_deep']};
            }}
            QTabBar::tab {{
                background-color: {COLOUR['bg_panel']};
                color: {COLOUR['text_secondary']};
                border: none;
                border-bottom: 3px solid transparent;
                padding: 10px 28px;
                font-size: 13px;
                font-weight: 600;
                letter-spacing: 0.5px;
            }}
            QTabBar::tab:selected {{
                color: {COLOUR['accent']};
                border-bottom: 3px solid {COLOUR['accent']};
                background-color: {COLOUR['bg_deep']};
            }}
            QTabBar::tab:hover:!selected {{
                color: {COLOUR['text_primary']};
                background-color: {COLOUR['bg_hover']};
            }}
        """)
        root.addWidget(self.tabs)

        # ── Tabs ──────────────────────────────────────────────────────
        self.tab_calculator = self._placeholder_tab("Calculator", "ui/calculator.py — coming next")
        self.tab_history    = self._placeholder_tab("History",    "Saved calculations will appear here")
        self.tab_admin      = self._placeholder_tab("Admin",      "ui/admin.py — price management & user admin")

        self.tabs.addTab(self.tab_calculator, "⚙  CALCULATOR")
        self.tabs.addTab(self.tab_history,    "📋  HISTORY")
        self.tabs.addTab(self.tab_admin,      "🔧  ADMIN")

        # ── Status bar ────────────────────────────────────────────────
        self._build_status_bar()

    def _build_header(self) -> QFrame:
        header = QFrame()
        header.setFixedHeight(56)
        header.setStyleSheet(f"""
            QFrame {{
                background-color: {COLOUR['bg_panel']};
                border-bottom: 1px solid {COLOUR['border']};
            }}
        """)

        layout = QHBoxLayout(header)
        layout.setContentsMargins(20, 0, 20, 0)
        layout.setSpacing(0)

        # Brand
        brand = QLabel("MatConCal")
        brand.setFont(QFont("Segoe UI", 15, QFont.Weight.Bold))
        brand.setStyleSheet(f"color: {COLOUR['text_primary']}; letter-spacing: 1px; border: none;")

        divider = QLabel(" | ")
        divider.setStyleSheet(f"color: {COLOUR['border']}; border: none;")

        zamefa = QLabel("ZAMEFA")
        zamefa.setStyleSheet(f"color: {COLOUR['accent']}; font-weight: 600; font-size: 13px; border: none;")

        layout.addWidget(brand)
        layout.addWidget(divider)
        layout.addWidget(zamefa)
        layout.addStretch()

        # User info
        role_badge = QLabel(self.role.upper())
        role_badge.setStyleSheet(f"""
            background-color: {COLOUR['bg_card']};
            color: {COLOUR['accent']};
            border: 1px solid {COLOUR['accent_dim']};
            border-radius: 3px;
            padding: 3px 10px;
            font-size: 11px;
            font-weight: 700;
            letter-spacing: 1px;
        """)

        user_label = QLabel(self.username)
        user_label.setStyleSheet(f"color: {COLOUR['text_secondary']}; font-size: 13px; border: none; margin-left: 10px;")

        logout_btn = QPushButton("Sign Out")
        logout_btn.setObjectName("secondary")
        logout_btn.setFixedHeight(30)
        logout_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: transparent;
                color: {COLOUR['text_secondary']};
                border: 1px solid {COLOUR['border']};
                border-radius: 3px;
                padding: 0 14px;
                font-size: 12px;
                margin-left: 16px;
            }}
            QPushButton:hover {{
                color: {COLOUR['text_primary']};
                border-color: {COLOUR['text_secondary']};
            }}
        """)
        logout_btn.clicked.connect(self._on_logout)

        layout.addWidget(role_badge)
        layout.addWidget(user_label)
        layout.addWidget(logout_btn)

        return header

    def _build_status_bar(self):
        sb = QStatusBar()
        sb.setStyleSheet(f"""
            QStatusBar {{
                background-color: {COLOUR['bg_panel']};
                color: {COLOUR['text_disabled']};
                border-top: 1px solid {COLOUR['border']};
                font-size: 11px;
                padding: 0 12px;
            }}
        """)
        self.setStatusBar(sb)
        sb.showMessage(f"Logged in as {self.username}  |  Role: {self.role}  |  MatConCal v1.0  |  ZAMEFA Die Shop")

    def _placeholder_tab(self, name: str, note: str) -> QWidget:
        """Temporary placeholder widget until the real tab is built."""
        w = QWidget()
        w.setStyleSheet(f"background-color: {COLOUR['bg_deep']};")
        layout = QVBoxLayout(w)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        title = QLabel(name)
        title.setFont(QFont("Segoe UI", 22, QFont.Weight.Bold))
        title.setStyleSheet(f"color: {COLOUR['text_primary']};")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        subtitle = QLabel(note)
        subtitle.setStyleSheet(f"color: {COLOUR['text_secondary']}; font-size: 13px;")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)

        layout.addWidget(title)
        layout.addSpacing(8)
        layout.addWidget(subtitle)
        return w

    # ------------------------------------------------------------------
    # ROLE VISIBILITY
    # ------------------------------------------------------------------

    def _apply_role_visibility(self):
        """Hide Admin tab for viewer role."""
        if self.role == "viewer":
            self.tabs.setTabVisible(2, False)

    # ------------------------------------------------------------------
    # TAB SWAP (called from main.py once real tabs are built)
    # ------------------------------------------------------------------

    def set_calculator_tab(self, widget: QWidget):
        self.tabs.removeTab(0)
        self.tabs.insertTab(0, widget, "⚙  CALCULATOR")
        self.tabs.setCurrentIndex(0)

    def set_history_tab(self, widget: QWidget):
        self.tabs.removeTab(1)
        self.tabs.insertTab(1, widget, "📋  HISTORY")

    def set_admin_tab(self, widget: QWidget):
        self.tabs.removeTab(2)
        self.tabs.insertTab(2, widget, "🔧  ADMIN")
        self._apply_role_visibility()

    # ------------------------------------------------------------------
    # ACTIONS
    # ------------------------------------------------------------------

    def _on_logout(self):
        from ui.login import LoginWindow
        self.login_window = LoginWindow()
        self.login_window.login_successful.connect(self._on_relogin)
        self.login_window.show()
        self.close()

    def _on_relogin(self, auth_result: dict):
        self.new_dashboard = DashboardWindow(auth_result)
        self.new_dashboard.show()
        self.login_window.close()