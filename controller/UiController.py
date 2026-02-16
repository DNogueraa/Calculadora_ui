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
        self.keyboard = Keyboard(self.btns_grip, self.accionesBotonesDigitos)




    def accionesBotonesDigitos(self, indice):
        self.displaySalida.updateDisplay(str(indice))




