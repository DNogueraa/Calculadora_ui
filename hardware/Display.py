from PySide6.QtCore import QObject
from PySide6.QtWidgets import QTextEdit


class Display(QObject):
    def __init__(self, raiz):
        super().__init__()
        self.widgetRaiz = raiz
        self.salida = self.widgetRaiz.findChild(QTextEdit, "TvSalida")

    def resetDisplay(self):
        if self.salida is None:
            self.salida.setText("0")



    def updateDisplay(self, element : str):

        self.salida.append(element)
