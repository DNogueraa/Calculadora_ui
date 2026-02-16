from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile, QIODevice
from PySide6.QtWidgets import QMainWindow

class LoadUi(QMainWindow):
    def __init__(self, ruta_ui: str):
        super().__init__()

        ui_file = QFile(ruta_ui)
        if not ui_file.open(QIODevice.ReadOnly):
            raise RuntimeError(f"No se ha podido abrir")

        loader = QUiLoader()
        self.window = loader.load(ui_file)
        self.setCentralWidget(self.window)
        ui_file.close()



