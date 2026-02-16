import sys
from PySide6.QtWidgets import QApplication
from controller.UiController import UiController

from ui.LoadUi import LoadUi

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = LoadUi("ui/calculadora.ui")
    controller = UiController(ventana)
    ventana.show()
    sys.exit(app.exec())


