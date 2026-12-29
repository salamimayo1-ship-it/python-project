import sys
from PyQt5.QtWidgets import (QButtonGroup, QWidget, QLabel, QApplication,
                             QGridLayout, QPushButton)
from PyQt5.QtCore import Qt
from basic_cal import add, sub, div, mul
class mainwindow(QWidget):
    def __init__(self):
        super().__init__()
        #self.setGeometry(500, 150, 500, 500)
        self.setWindowTitle("MY CALCULATOR")
        self.store_num = []
        self.store_oprt = []
        self.label = QLabel("HELLO", self)
        self.label_cl = QPushButton("AC", self)
        self.label_dv = QPushButton("/", self)
        self.label_mt = QPushButton("*", self)
        self.label_dl = QPushButton("x", self)
        self.label1 = QPushButton("1", self)
        self.label2 = QPushButton("2", self)
        self.label3 = QPushButton("3", self)
        self.label_st = QPushButton("-", self)
        self.label4 = QPushButton("4", self)
        self.label5 = QPushButton("5", self)
        self.label6 = QPushButton("6", self)
        self.label_ad = QPushButton("+", self)
        self.label7 = QPushButton("7", self)
        self.label8 = QPushButton("8", self)
        self.label9 = QPushButton("9", self)
        self.label_eq = QPushButton("=", self)
        self.label_per = QPushButton("%", self)
        self.label0 = QPushButton("0", self)
        self.label_dt = QPushButton(".", self)
        self.label_mr = QPushButton("+/-", self)

        self.group1 = QButtonGroup(self)
        self.group2 = QButtonGroup(self)

        self.label_cl.setObjectName("label_cl")
        self.label_dv.setObjectName("label_dv")
        self.label_mt.setObjectName("label_mt")
        self.label_st.setObjectName("label_st")
        self.label_ad.setObjectName("label_ad")
        self.label_eq.setObjectName("label_eq")
        self.label_per.setObjectName("label_per")
        self.label_dl.setObjectName("label_dl")

        self.initUI()

    def initUI(self):
        self.setStyleSheet("""  QWidget{background-color: hsl(180,4%,5%);}
                                QLabel{color: white;
                                        font-size: 50px;}
                                QPushButton{
                                        background-color: hsl(120,1%,15%);
                                        color: white;
                                        padding: 10px 25px;
                                        font-size: 40px;
                                        font-family: TimeNewRoman;
                                        border-radius: 20px;
                                        margin: 5px;
                                        }
                                QPushButton:hover{background-color: white;
                                                    color: black;}
                                QPushButton#label_cl, QPushButton#label_per, QPushButton#label_dl
                                        {
                                    background-color: hsl(0,5%,66%);
                                        }
                                QPushButton#label_dv, QPushButton#label_mt, QPushButton#label_st, 
                                QPushButton#label_ad, QPushButton#label_eq
                                        {
                                    background-color: hsl(34,80%,49%);
                                        }""")
        grid = QGridLayout(self)

        grid.addWidget(self.label, 0, 0, 1, 4)

        grid.addWidget(self.label_dl, 1, 0)
        grid.addWidget(self.label_cl, 1, 1)
        grid.addWidget(self.label_per, 1, 2)
        grid.addWidget(self.label_dv, 1, 3)

        grid.addWidget(self.label1, 4, 0)
        grid.addWidget(self.label2, 4, 1)
        grid.addWidget(self.label3, 4, 2)
        grid.addWidget(self.label_ad, 4, 3)

        grid.addWidget(self.label4, 3, 0)
        grid.addWidget(self.label5, 3, 1)
        grid.addWidget(self.label6, 3, 2)
        grid.addWidget(self.label_st, 3, 3)

        grid.addWidget(self.label7, 2, 0)
        grid.addWidget(self.label8, 2, 1)
        grid.addWidget(self.label9, 2, 2)
        grid.addWidget(self.label_mt, 2, 3)

        grid.addWidget(self.label_mr, 5, 0)
        grid.addWidget(self.label0, 5, 1)
        grid.addWidget(self.label_dt, 5, 2)
        grid.addWidget(self.label_eq, 5, 3)

        self.label.setAlignment(Qt.AlignRight)

        self.group1.addButton(self.label_ad)
        self.group1.addButton(self.label_mt)
        self.group1.addButton(self.label_dv)
        self.group1.addButton(self.label_per)
        self.group1.addButton(self.label_eq)
        self.group1.addButton(self.label_st)
        self.group1.addButton(self.label_dl)
        self.group1.addButton(self.label_cl)

        self.group2.addButton(self.label0)
        self.group2.addButton(self.label1)
        self.group2.addButton(self.label2)
        self.group2.addButton(self.label3)
        self.group2.addButton(self.label4)
        self.group2.addButton(self.label5)
        self.group2.addButton(self.label6)
        self.group2.addButton(self.label7)
        self.group2.addButton(self.label8)
        self.group2.addButton(self.label9)

        self.group1.setExclusive(True)
        self.group2.setExclusive(True)

        self.label_ad.setCheckable(True)
        self.label_st.setCheckable(True)

        self.group2.buttonClicked.connect(self.get_num)
        self.group1.buttonClicked.connect(self.get_oprt)
        self.connect()

    def connect(self):

        self.label_cl.clicked.connect(self.cl_ui)
        self.label_dv.clicked.connect(self.dv_ui)
        self.label_mt.clicked.connect(self.mt_ui)
        self.label_dl.clicked.connect(self.on_click)
        self.label1.clicked.connect(self.num1)
        self.label2.clicked.connect(self.num2)
        self.label3.clicked.connect(self.num3)
        self.label_st.clicked.connect(self.sub_ui)
        self.label4.clicked.connect(self.num4)
        self.label5.clicked.connect(self.num5)
        self.label6.clicked.connect(self.num6)
        self.label_ad.clicked.connect(self.add_ui)
        self.label7.clicked.connect(self.num7)
        self.label8.clicked.connect(self.num8)
        self.label9.clicked.connect(self.num9)
        self.label_eq.clicked.connect(self.eq)
        self.label_per.clicked.connect(self.per)
        self.label0.clicked.connect(self.num0)
        self.label_dt.clicked.connect(self.dt)
        self.label_mr.clicked.connect(self.mr)

    def get_num(self, button):
        self.store_num.append(button.text())

    def get_oprt(self, button):
        self.store_oprt.append(button.text())

    def mt_ui(self):
        self.label.setText(self.label_mt.text())

    def per(self):
        self.label.setText(self.label_per.text())

    def dv_ui(self):
        self.label.setText(self.label_dv.text())

    def mr(self):
        self.label.setText(self.label_mr.text())

    def cl_ui(self):
        self.label.setText(" ")

    def dt(self):
        self.label.setText(self.label_dt.text())

    def add_ui(self):
        self.label.setText(self.label_ad.text())

    def sub_ui(self):
        self.label.setText(self.label_st.text())

    def num1(self):
        self.label.setText(self.label1.text())

    def num2(self):
        self.label.setText(self.label2.text())

    def num3(self):
        self.label.setText(self.label3.text())

    def num4(self):
        self.label.setText(self.label4.text())

    def num5(self):
        self.label.setText(self.label5.text())

    def num6(self):
        self.label.setText(self.label6.text())

    def num7(self):
        self.label.setText(self.label7.text())

    def num8(self):
        self.label.setText(self.label8.text())

    def num9(self):
        self.label.setText(self.label9.text())

    def num0(self):
        self.label.setText(self.label0.text())

    def eq(self):
        input1 = int(self.store_num[0])
        input2 = int(self.label.text())
        if self.store_oprt[0] == "+":
            result = add(input1, input2)
            self.label.setText(str(result))
        elif self.store_oprt[0] == "-":
            result = sub(input1, input2)
            self.label.setText(str(result))
        elif self.store_oprt[0] == "*":
            result = mul(input1, input2)
            self.label.setText(str(result))
        elif self.store_oprt[0] == "/":
            result = div(input1, input2)
            self.label.setText(str(result))
    def on_click(self):
        pass

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = mainwindow()
    window.show()
    sys.exit(app.exec_())