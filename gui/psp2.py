import math
import os
from PyQt5 import QtWidgets, uic



def f(x, dof):
    num = math.gamma((dof + 1) / 2)
    den = math.sqrt(dof * math.pi) * math.gamma(dof / 2)
    return num / den * (1 + (x**2 / dof)) ** (-(dof + 1) / 2)


def simpson(x, dof, n):
    w = x / n
    suma = f(0, dof) + f(x, dof)

    for i in range(1, n):
        xi = i * w
        if i % 2 == 0:
            suma += 2 * f(xi, dof)
        else:
            suma += 4 * f(xi, dof)

    return (w / 3) * suma


class VentanaPSP2(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()

        # ✅ RUTA CORRECTA DEL .ui
        ruta_ui = os.path.join(os.path.dirname(__file__), "interfaz.ui")
        uic.loadUi(ruta_ui, self)

        self.boton.clicked.connect(self.calcular)

    def calcular(self):
        try:
            dof = float(self.input_dof.text())
            x = float(self.input_x.text())
            n = int(self.input_seg.text())

            if n % 2 != 0:
                self.resultado.setText("n debe ser par")
                return

            p = simpson(x, dof, n)

            self.resultado.setText(str(round(p, 6)))

        except:
            self.resultado.setText("Error")