from Areas.Circulo import Circulo
from PyQt5.QtWidgets import QDialog
from PyQt5 import uic

class Mcirculo(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("Ui/Circulo.ui", self)
        self.but.clicked.connect(self.calcular_circulo)
    def calcular_circulo(self):
        radio = float(self.tex1.text())
        circulo = Circulo(radio)
        self.res.setText(str(circulo.area()))
