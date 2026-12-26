import sys
from PyQt5.QtWidgets import (QLineEdit, QWidget, QHBoxLayout,
                             QVBoxLayout, QApplication, QLabel,
                             QPushButton)
from PyQt5.QtCore import Qt, QTime, QTimer
from PyQt5.QtGui import QFontDatabase, QFont, QIcon, QPixmap
import pygame


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.Label = QLabel(self)
        self.LineEdit = QLineEdit(self)
        self.PushButton = QPushButton("Sumbit", self)

        self.initui()
    def initui(self):
        self.setGeometry(200, 200, 500, 500)
        self.LineEdit.setGeometry(10, 10, 150, 50)
        self.PushButton.setGeometry(160, 10, 110, 50)
        self.LineEdit.setPlaceholderText("Set alarm time")
        self.setStyleSheet("""{QpushButton: font-size}""")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())