import ast

from PySide6.QtWidgets import QWidget
from hardware.Display import Display
from ui.LoadUi import LoadUi
from hardware.Keyboard import Keyboard

class UiController:
    def __init__(self, loadUI):

        self.centralWidget = loadUI.centralWidget()
        self.contenedor = loadUI.findChild(QWidget, "contenedor")
        self.display = loadUI.findChild(QWidget, "display")
        self.displaySalida = Display(self.display)
        self.btns_grip = loadUI.findChild(QWidget, "btns_grip")
        self.keyboard = Keyboard(self.btns_grip, self.controladorBotonesDigitos, self.controladorBotonesEspeciales)
        self.contador_agru = 0




    def controladorBotonesDigitos(self, indice):
        self.displaySalida.updateDisplay(str(indice))

    def controladorBotonesEspeciales(self, element):

        if element == "ac":
            self.contador_agru = 0
            self.displaySalida.resetDisplay()
        elif element == "agru":
            self.contador_agru += 1
            if self.contador_agru == 1:
                self.displaySalida.updateDisplay("(")
            else:
                self.displaySalida.updateDisplay(")")
                self.contador_agru = 0
        elif element == "porc":
            self.displaySalida.updateDisplay("%")
        elif element == "desc":
            self.displaySalida.updateDisplay(",")
        elif element == "div":
            self.displaySalida.updateDisplay("/")
        elif element == "equal":
            self.ejecutarOperacion()
            # TODO: DEBE ARROJAR EL RESULTADO

        elif element == "mul":
            self.displaySalida.updateDisplay("x")
        elif element == "rest":
            self.displaySalida.updateDisplay("-")
        elif element == "sum":
            self.displaySalida.updateDisplay("+")

    def ejecutarOperacion(self):
        operacion = self.displaySalida.getOperacion().lower()
        #resultado = eval(operacion)
        resultado = operacion
        self.displaySalida.updateDisplay(str(resultado))
        print(f"Esta es la operacion en memoria {operacion}")
        print(f"Este es el resultado {resultado}")






