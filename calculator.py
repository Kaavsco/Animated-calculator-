import sys
from functools import partial
from PyQt5.QtCore import Qt, QPropertyAnimation, QEasingCurve, QTimer, QUrl
from PyQt5.QtGui import QFont, QPixmap, QColor
from PyQt5.QtMultimedia import QSoundEffect
from PyQt5.QtWidgets import (
    QApplication, QGridLayout, QLabel, QPushButton,
    QWidget, QHBoxLayout, QGraphicsDropShadowEffect, QVBoxLayout
)

class Calculator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Calculator")
        self.setFixedSize(750, 500)
        self.light_theme = True

        self.setStyleSheet("background-color: #FFFFE0;")

        self.buttons = [
            ["1", "2", "3", "C"],
            ["4", "5", "6", "D"],
            ["7", "8", "9", "/"],
            [".", "0", "*", "%"],
            ["^", "+", "-", "="]
        ]

        self.layout1 = QGridLayout()
        self.layout1.setSpacing(10)

        # Display label
        self.label = QLabel("0")
        self.label.setFont(QFont("Comic Sans MS", 20))
        self.label.setFixedHeight(100)
        self.label.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
        self.label.setStyleSheet("""
            QLabel {
                background-color: #FFE6F0;
                border: 3px solid #FFB6C1;
                border-radius: 15px;
                padding: 10px;
            }
        """)
        label_shadow = QGraphicsDropShadowEffect()
        label_shadow.setBlurRadius(25)
        label_shadow.setOffset(3, 3)
        label_shadow.setColor(QColor(150, 150, 150, 160))
        self.label.setGraphicsEffect(label_shadow)

        # Left and Right flower icons
        left_flower = QLabel()
        left_flower.setPixmap(QPixmap("sakura.png").scaled(50, 50, Qt.KeepAspectRatio, Qt.SmoothTransformation))

        right_flower = QLabel()
        right_flower.setPixmap(QPixmap("sakura.png").scaled(50, 50, Qt.KeepAspectRatio, Qt.SmoothTransformation))

        # Theme toggle button
        self.theme_btn = QPushButton("🌙")
        self.theme_btn.setFixedSize(40, 40)
        self.theme_btn.setStyleSheet("border: none; background: transparent;")
        self.theme_btn.clicked.connect(self.toggle_theme)

        # Display layout
        display_layout = QHBoxLayout()
        display_layout.setSpacing(15)
        display_layout.addWidget(left_flower)
        display_layout.addSpacing(10)
        display_layout.addWidget(self.label, stretch=1)
        display_layout.addSpacing(10)
        display_layout.addWidget(right_flower)
        display_layout.addWidget(self.theme_btn)

        self.layout1.addLayout(display_layout, 0, 0, 1, 4)

        self.add_buttons()

        self.numbers = [str(i) for i in range(10)]
        self.operators = ["+", "-", "*", "/", "%", "^", "="]

        # Main layout
        main_layout = QVBoxLayout()
        center = QWidget()
        center.setLayout(self.layout1)
        main_layout.addWidget(center)
        self.setLayout(main_layout)

        # Sound effect
        self.sound = QSoundEffect()
        self.sound.setSource(QUrl.fromLocalFile("button.wav"))  # Must be in the same folder
        self.sound.setVolume(0.3)

        # Fade-in animation
        self.setWindowOpacity(0)
        self.fade_anim = QPropertyAnimation(self, b"windowOpacity")
        self.fade_anim.setDuration(800)
        self.fade_anim.setStartValue(0)
        self.fade_anim.setEndValue(1)
        QTimer.singleShot(100, self.fade_anim.start)

        self.show()

    def toggle_theme(self):
        if self.light_theme:
            self.setStyleSheet("background-color: #2C2C2C;")
            self.label.setStyleSheet("""
                QLabel {
                    background-color: #444;
                    color: white;
                    border: 3px solid #777;
                    border-radius: 15px;
                    padding: 10px;
                }
            """)
            self.theme_btn.setText("🌞")
        else:
            self.setStyleSheet("background-color: #FFFFE0;")
            self.label.setStyleSheet("""
                QLabel {
                    background-color: #FFE6F0;
                    border: 3px solid #FFB6C1;
                    border-radius: 15px;
                    padding: 10px;
                }
            """)
            self.theme_btn.setText("🌙")
        self.light_theme = not self.light_theme

    def add_buttons(self):
        for i, row in enumerate(self.buttons):
            for j, btn_text in enumerate(row):
                btn = QPushButton(btn_text)
                btn.setFont(QFont("Comic Sans MS", 14))
                btn.setStyleSheet("""
                    QPushButton {
                        background-color: #D8BFD8;
                        border: none;
                        border-radius: 20px;
                        padding: 10px 20px;
                        font-weight: bold;
                        min-width: 60px;
                        min-height: 40px;
                    }
                    QPushButton:hover {
                        background-color: #EBDCF1;
                    }
                """)
                shadow = QGraphicsDropShadowEffect()
                shadow.setBlurRadius(15)
                shadow.setOffset(2, 2)
                shadow.setColor(QColor(100, 100, 100, 120))
                btn.setGraphicsEffect(shadow)
                btn.clicked.connect(partial(self.button_click_event, btn_text, btn))
                self.layout1.addWidget(btn, i + 1, j)

    def animate_button(self, button):
        anim = QPropertyAnimation(button, b"geometry")
        anim.setDuration(120)
        rect = button.geometry()
        anim.setStartValue(rect)
        anim.setEndValue(rect.adjusted(3, 3, -3, -3))
        anim.setEasingCurve(QEasingCurve.OutQuad)
        anim.setLoopCount(2)
        anim.setDirection(QPropertyAnimation.Backward)
        anim.start()
        self.anim = anim

    def button_click_event(self, btn_text, btn):
        self.animate_button(btn)
        self.sound.play()

        old = self.label.text()
        if old == "0":
            old = ""
        new = ""

        if btn_text in self.numbers:
            new = old + btn_text
        elif btn_text in self.operators and btn_text != "=":
            if old and old[-1] in self.operators:
                new = old[:-1] + btn_text
            else:
                new = old + btn_text
        elif btn_text == ".":
            if old and old[-1].isdigit():
                new = old + "."
            else:
                new = old + "0."
        elif btn_text == "C":
            new = ""
        elif btn_text == "D":
            new = old[:-1]
        elif btn_text == "=":
            expr = old.replace("^", "**")
            try:
                result = str(eval(expr))
                new = result
            except:
                new = "Error"

        if not new:
            new = "0"

        self.label.setText(new)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = Calculator()
    sys.exit(app.exec_())


