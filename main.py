import sys
from PyQt5.QtWidgets import QApplication
from Clases.Load import Menu_Principal

def main():
    app = QApplication(sys.argv)
    Area = Menu_Principal()
    Area.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()