from PySide6.QtCore import QObject
from PySide6.QtGui import QTextCursor
from PySide6.QtWidgets import QTextEdit, QPlainTextEdit


class Display(QObject):
    def __init__(self, raiz):
        super().__init__()
        self.widgetRaiz = raiz
        self.salida = self.widgetRaiz.findChild(QPlainTextEdit, "TvSalida")

        if not self.salida:
            raise RuntimeError("No se encontró el QPlainTextEdit 'TvSalida' en la UI")

            # Valor inicial
        self.salida.setPlainText("0")
        self._cursor_al_final()

    '''
    Aseguramos el cursor siempre se encuentre al lado izquierdo 
    '''

    def _cursor_al_final(self):
        cursor = self.salida.textCursor()
        cursor.movePosition(QTextCursor.End)
        self.salida.setTextCursor(cursor)

    '''
    Aseguramos que la pantalla al no tener datos este en 0
    '''

    def resetDisplay(self):
        texto = self.salida.toPlainText().strip()
        if texto == "":
            self.salida.setPlainText("0")
            self._cursor_al_final()

    '''
    Actualizamos los digitos que hay en la pantalla
    '''

    def updateDisplay(self, element: str):
        # Evitar saltos de línea
        element = element.replace("\n", "").replace("\r", "")

        actual = self.salida.toPlainText().replace("\n", "").replace("\r", "")

        # Si está en "0", reemplaza; si no, concatena
        if actual.strip() == "0":
            self.salida.setPlainText(element)
        else:
            self.salida.setPlainText(actual + element)

        self._cursor_al_final()