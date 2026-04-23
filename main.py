import sys
from PyQt5.QtWidgets import *
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt, QTimer
from predict import predict_url


class PhishingApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Phishing Detector Pro")
        self.setMinimumSize(1000, 650)

        self.loading_step = 0
        self.init_ui()

    def init_ui(self):
        main_layout = QVBoxLayout()

        # ===== TITLE =====
        title = QLabel("🔐 Phishing URL Detector")
        title.setAlignment(Qt.AlignCenter)
        title.setFont(QFont("Segoe UI", 22, QFont.Bold))

        # ===== CARD =====
        card = QFrame()
        card.setMaximumWidth(750)
        card.setStyleSheet("""
            QFrame {
                background: rgba(20, 20, 20, 0.9);
                border-radius: 18px;
                border: 1px solid rgba(255,255,255,0.1);
            }
        """)

        layout = QVBoxLayout()
        layout.setSpacing(18)
        layout.setContentsMargins(25, 25, 25, 25)

        # ===== INPUT =====
        input_layout = QHBoxLayout()

        self.input = QLineEdit()
        self.input.setPlaceholderText("Enter URL")
        self.input.setFixedHeight(42)
        self.input.returnPressed.connect(self.check_url)

        self.button = QPushButton("Analyze")
        self.button.setFixedWidth(130)
        self.button.setFixedHeight(42)
        self.button.clicked.connect(self.check_url)

        input_layout.addWidget(self.input)
        input_layout.addWidget(self.button)

        # ===== STATUS =====
        self.result = QLabel("")
        self.result.setAlignment(Qt.AlignCenter)
        self.result.setFont(QFont("Segoe UI", 16, QFont.Bold))

        # ===== LOADING =====
        self.loading = QLabel("")
        self.loading.setAlignment(Qt.AlignCenter)

        # ===== REPORT =====
        self.report_box = QTextEdit()
        self.report_box.setReadOnly(True)
        self.report_box.setFixedHeight(220)

        layout.addLayout(input_layout)
        layout.addWidget(self.loading)
        layout.addWidget(self.result)
        layout.addWidget(self.report_box)

        card.setLayout(layout)

        # CENTER ALIGN
        center = QHBoxLayout()
        center.addStretch()
        center.addWidget(card)
        center.addStretch()

        main_layout.addStretch()
        main_layout.addWidget(title)
        main_layout.addLayout(center)
        main_layout.addStretch()

        self.setLayout(main_layout)
        self.apply_styles()

    def apply_styles(self):
        self.setStyleSheet("""
            QWidget {
                background: qlineargradient(x1:0,y1:0,x2:1,y2:1,
                stop:0 #0f2027, stop:1 #2c5364);
                color: white;
            }

            QLineEdit {
                background: rgba(255,255,255,0.08);
                border-radius: 10px;
                padding: 8px;
            }

            QPushButton {
                background: #00e6ff;
                border-radius: 10px;
                color: black;
            }

            QPushButton:hover {
                background: #00bcd4;
            }

            QTextEdit {
                background: rgba(255,255,255,0.05);
                border-radius: 10px;
                padding: 10px;
            }
        """)

    # ===== LOADING ANIMATION =====
    def animate_loading(self):
        dots = "." * (self.loading_step % 4)
        self.loading.setText(f"Analyzing{dots}")
        self.loading_step += 1

    def check_url(self):
        url = self.input.text().strip()

        if not url:
            self.result.setText("⚠ Enter a URL")
            return

        if not url.startswith("http"):
            url = "https://" + url

        self.timer = QTimer()
        self.timer.timeout.connect(self.animate_loading)
        self.timer.start(250)

        QTimer.singleShot(1000, lambda: self.run_analysis(url))

    def run_analysis(self, url):
        self.timer.stop()
        self.loading.setText("")

        result, report, summary = predict_url(url)

        # STATUS
        if result == "Phishing":
            self.result.setText("🔴 PHISHING DETECTED")
            self.result.setStyleSheet("color:red;")
        else:
            self.result.setText("🟢 SAFE WEBSITE")
            self.result.setStyleSheet("color:lightgreen;")

        # REPORT
        text = summary + "\n\n"
        for r in report:
            text += r + "\n"

        self.report_box.setText(text)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PhishingApp()
    window.show()
    sys.exit(app.exec_())