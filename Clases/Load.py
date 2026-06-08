import sys
from Clases.Load_T import Mtriangulo
from Clases.Load_R import Mrectangulo
from Clases.Load_O import Mcirculo
from PyQt5.QtWidgets import QApplication
from PyQt5.QtWidgets import QMainWindow
from PyQt5 import uic

class Menu_Principal(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("Ui/main.ui", self)
        self.actionArea_Triangulo.triggered.connect(self.Triangulo)
        self.actionArea_Rectangulo.triggered.connect(self.Rectangulo)
        self.actionArea_Circulo.triggered.connect(self.Circulo)
        self.actionSalir.triggered.connect(self.salir)
    def Triangulo(self):
        self.hide()
        self.Triangulo = Mtriangulo()
        self.Triangulo.show()
    def Rectangulo(self):
        self.hide()
        self.Rectangulo = Mrectangulo()
        self.Rectangulo.show()
    def Circulo(self):
        self.hide()
        self.Circulo = Mcirculo()
        self.Circulo.show()
    def salir(self):
        self.close()
        
    