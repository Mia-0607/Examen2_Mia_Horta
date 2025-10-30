from PyQt5 import QtWidgets, uic
from modelo.usuariodao import UsuarioDAO
from load.frameless_mixin import FramelessWindow

class Load_ui_login(FramelessWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/ui_login.ui", self)

        self.usuariodao = UsuarioDAO()
        
        self.boton_login.clicked.connect(self.on_click_login)
        self.boton_salir.clicked.connect(lambda: self.close())
        

    def on_click_login(self):
        usuario = self.usuario_LE.text().strip()
        password = self.contrasena_LE.text().strip()

        # Limpiar campos inmediatamente
        self.usuario_LE.clear()
        self.contrasena_LE.clear()

        if not usuario or not password:
            QtWidgets.QMessageBox.warning(self, "Login", "Ingresa usuario y contraseña")
            return

        # Validar con la BD
        self.usuariodao.cliente.nombre_usuario = usuario
        self.usuariodao.cliente.password = password
        filas = self.usuariodao.validarUsuario()

        if filas and len(filas) > 0:
            from load.load_ui_menu import Load_ui_menu
            self.menu = Load_ui_menu(login_window=self)
            self.menu.show()
            self.hide()
        else:
            QtWidgets.QMessageBox.warning(self, "Login", "Usuario o contraseña incorrectos")
            
