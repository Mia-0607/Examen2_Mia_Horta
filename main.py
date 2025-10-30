import sys
from PyQt5 import QtWidgets
from load.load_ui_login import Load_ui_login

def main():
    app = QtWidgets.QApplication(sys.argv)

    login = Load_ui_login()
    login.show()

    sys.exit(app.exec_())
    self.boton_login.clicked.connect(self.on_click_login)

if __name__ == "__main__":
    main()
