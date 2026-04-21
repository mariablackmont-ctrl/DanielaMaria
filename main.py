import sys
from PyQt5 import QtWidgets

# MENÚ PRINCIPAL
from gui.menu_principal import Ui_MainWindow

# PSP1
from gui.ventana_psp1 import Ui_Dialog
from psp.ejercicio1.psp1 import calcular_regresion, predecir

# PSP2
from gui.psp2 import VentanaPSP2


# ---------------- PSP1 ----------------
class VentanaPSP1(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)

        self.ui.boton_calcular.clicked.connect(self.calcular)

    def calcular(self):
        x = [130,650,99,150,128,302,95,945,368,961]
        y = [186,699,132,272,291,331,199,1890,788,1601]

        b0, b1, r, r2 = calcular_regresion(x, y)

        xk = float(self.ui.edit_xk.text())
        yk = predecir(b0, b1, xk)

        self.ui.label_10.setText(str(round(b0, 4)))
        self.ui.label_11.setText(str(round(b1, 4)))
        self.ui.label_9.setText(str(round(r, 4)))
        self.ui.label_12.setText(str(round(r2, 4)))
        self.ui.label_8.setText(str(round(yk, 4)))


# ---------------- MENÚ PRINCIPAL ----------------
class MenuPrincipal(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # ✅ CONEXIONES CORRECTAS
        self.ui.actionPSP1.triggered.connect(self.abrir_psp1)
        self.ui.actionPSP2_2.triggered.connect(self.abrir_psp2)  # 👈 ESTE ERA EL ERROR

        self.ui.actionsalir.triggered.connect(self.close)

    def abrir_psp1(self):
        self.ventana_psp1 = VentanaPSP1()
        self.ventana_psp1.show()

    def abrir_psp2(self):
        self.ventana_psp2 = VentanaPSP2()
        self.ventana_psp2.show()


# ---------------- MAIN ----------------
if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    ventana = MenuPrincipal()
    ventana.show()
    sys.exit(app.exec_())