import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QGridLayout
from PyQt5.QtCore import Qt, QTimer, QTime, QDate
from PyQt5.QtGui import QFont, QFontDatabase, QIcon

class widget(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("MY DIGITAL CLOCK")
        self.icon = QIcon("image.png")
        self.setWindowIcon(self.icon)
        #self.setGeometry(500, 300, 200, 100)
        self.label1 = QLabel(self)
        self.label2 = QLabel(self)

        self.timer = QTimer(self)


        self.initui()

    def initui(self):
        grid = QGridLayout(self)
        grid.addWidget(self.label1, 0, 0)
        grid.addWidget(self.label2, 1, 0)

        self.label1.setAlignment(Qt.AlignCenter)
        self.label2.setAlignment(Qt.AlignCenter)


        self.label1.setStyleSheet("color: green;")
        self.label2.setStyleSheet("color: green;"
                                  "font-family: Arial;"
                                  "font-size: 50px;"
                                  "font-weight: bold;")

        self.setStyleSheet("background-color: black;")

       # self.setLayout(hbox)
        try:
            font_id = QFontDatabase.addApplicationFont("DS-DIGIT.TTF")
            font_family = QFontDatabase.applicationFontFamilies(font_id)[0]
            my_font = QFont(font_family, 150)
            #my_font2 = QFont(font_family, 50)
            self.label1.setFont(my_font)
            #self.label2.setFont(my_font2)
        except IndexError:
            self.label1.setText("No font family found")

        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)

        self.update_time()

    def update_time(self):
        current_time = QTime.currentTime().toString("hh:mm:ss AP")
        current_date = QDate.currentDate().toString("dd MMM, yyyy   ddd")

        self.label1.setText(current_time)
        self.label2.setText(current_date)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    widgets = widget()
    widgets.show()
    sys.exit(app.exec_())
