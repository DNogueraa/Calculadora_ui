from PySide6.QtCore import QObject
from PySide6.QtWidgets import QPushButton



class Keyboard(QObject):
    def __init__(self, raiz, on_key_pressed):
        super().__init__()
        self.widget_raiz  = raiz
        self.on_key_pressed = on_key_pressed  # <- referencia al método del controlador
        self.botones = {}

        self.cargarBotones()

    '''
    Carga los botones numericos y lo guarda en un diccionario
    '''

    def cargarBotones(self):
        # Extrae los botones pushButton_0 a pushButton_9 del widget raíz
        for i in range(10):
            boton = self.widget_raiz.findChild(QPushButton, f"pushButton_{i}")
            self.loadSignal(boton, i)
            if boton is not None:
                self.botones[i] = boton
                print(f"Botón {i} encontrado")
            else:
                print(f"Botón {i} NO encontrado")


    '''
    Carga las señales de cada botón
    '''
    def loadSignal(self, boton, indice):

        boton.clicked.connect(lambda: self.on_key_pressed(indice))


'''    def accionesBotones(self, indice):
        Display.updateDisplay(str(indice))'''

