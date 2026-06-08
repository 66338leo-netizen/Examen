from Areas.Triangulo import Triangulo
from PyQt5.QtWidgets import QDialog
from PyQt5 import uic

class Mtriangulo(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("Ui/Triangulo.ui", self)
        self.but.clicked.connect(self.calcular_triangulo)
    def calcular_triangulo(self):
        base = float(self.tex1.text())
        altura = float(self.tex2.text())
        triangulo = Triangulo(base, altura)
        self.res.setText(str(triangulo.area()))