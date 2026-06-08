from Areas.Rectangulo import rectangulo
from PyQt5.QtWidgets import QDialog
from PyQt5 import uic

class Mrectangulo(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("Ui/Rectangulo.ui", self)
        self.but.clicked.connect(self.calcular_rectangulo)
    def calcular_rectangulo(self):
        base = float(self.tex1.text())
        altura = float(self.tex2.text())
        rectan= rectangulo(base, altura)
        self.res.setText(str(rectan.area()))