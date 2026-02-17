from PySide6.QtCore import QObject
from PySide6.QtWidgets import QPushButton



class Keyboard(QObject):
    def __init__(self, raiz, slotDigit, slotSpecial):
        super().__init__()
        self.widget_raiz  = raiz
        self.slotDigit = slotDigit
        self.slotSpecial = slotSpecial
        self.botonesDigitos = {}
        self.botonesEspeciales = {}

        self.cargarBotonesDigitos()
        self.cargarBotonesEspeciales()

    '''
    Carga los botones numericos y lo guarda en un diccionario
    '''

    def cargarBotonesDigitos(self):
        for i in range(10):
            boton = self.widget_raiz.findChild(QPushButton, f"pushButton_{i}")
            self.loadSignalDigit(boton, i)
            if boton is not None:
                self.botonesDigitos[i] = boton
                print(f"Botón {i} encontrado")
            else:
                print(f"Botón {i} NO encontrado")


    '''
    Carga los botones de operaciones y otros
    '''

    def cargarBotonesEspeciales(self):
        operadores = ["AC", "agru", "desc","div","equal","mul","porc","rest","sum"]
        for i in range(len(operadores)):
            boton = self.widget_raiz.findChild(QPushButton, f"pushButton_{operadores[i]}")
            self.loadSignalSpecial(boton, operadores[i])
            if boton is not None:
                self.botonesDigitos[i] = boton
                print(f"Botón especial {i} encontrado")
            else:
                print(f"Botón especial {i} NO encontrado")

    '''
    Carga las señales de cada botón especial
    '''

    def loadSignalSpecial(self, boton, identificadorBoton : str):
        boton.clicked.connect(lambda: self.slotSpecial(identificadorBoton.lower().strip()))

    '''
    Carga las señales de cada botón
    '''
    def loadSignalDigit(self, boton, indice):

        boton.clicked.connect(lambda: self.slotDigit(indice))




