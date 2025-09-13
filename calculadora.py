import sys
from PyQt5.QtWidgets import QApplication, QWidget, QGridLayout, QPushButton, QLineEdit
from PyQt5.QtGui import QIcon

class Calculadora(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Calculadora")
        self.setWindowIcon(QIcon("icono.ico"))
        self.setGeometry(200, 200, 300, 400)

        self.crear_ui()

    def crear_ui(self):
        # Layout principal
        grid = QGridLayout()
        self.setLayout(grid)

        # Campo de texto (pantalla)
        self.pantalla = QLineEdit()
        self.pantalla.setReadOnly(True)
        self.pantalla.setFixedHeight(50)
        grid.addWidget(self.pantalla, 0, 0, 1, 4)

        # Botones
        botones = [
            ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
            ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
            ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
            ("0", 4, 0), (".", 4, 1), ("C", 4, 2), ("+", 4, 3),
            ("=", 5, 0, 1, 4)
        ]

        for texto, fila, col, *extra in botones:
            span_filas = extra[0] if extra else 1
            span_cols = extra[1] if len(extra) > 1 else 1
            boton = QPushButton(texto)
            boton.setFixedHeight(50)
            boton.clicked.connect(lambda _, t=texto: self.on_click(t))
            grid.addWidget(boton, fila, col, span_filas, span_cols)

    def on_click(self, texto):
        if texto == "C":
            self.pantalla.setText("")
        elif texto == "=":
            try:
                resultado = str(eval(self.pantalla.text()))
                self.pantalla.setText(resultado)
            except:
                self.pantalla.setText("Error")
        else:
            self.pantalla.setText(self.pantalla.text() + texto)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = Calculadora()
    ventana.show()
    sys.exit(app.exec_())
