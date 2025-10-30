from PyQt5 import QtWidgets, uic
from load.frameless_mixin import FramelessWindow
from load.load_ui_productos import Load_ui_productos
from load.load_ui_clientes import Load_ui_clientes

class Load_ui_menu(FramelessWindow):
    def __init__(self, login_window=None):
        super().__init__()
        uic.loadUi("ui/ui_menu.ui", self)
        self.login_window = login_window
        
        # botones del menú
        self.boton_productos.clicked.connect(self.abrir_productos)
        self.boton_clientes.clicked.connect(self.abrir_clientes)
        self.boton_cerrar_sesion.clicked.connect(self.cerrar_sesion)
        #Cerrar ventana
        self.boton_salir.clicked.connect(lambda: self.close())
        

    def abrir_productos(self):
        self.productos = Load_ui_productos(parent_menu=self)
        self.productos.show()
        self.hide()

    def abrir_clientes(self):
        self.clientes = Load_ui_clientes(parent_menu=self)
        self.clientes.show()
        self.hide()

    def cerrar_sesion(self):
        # regresar al login
        if self.login_window is not None:
            self.login_window.show()
        self.close()
        