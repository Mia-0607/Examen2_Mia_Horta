import pyodbc

class ConexionBD:
    def __init__(self):
        self.conexion = ""
        
    def establecerrConexionBD(self):
        try:
            self.conexion = pyodbc.connect("DRIVER={SQL Server};SERVER=LAPTOP-7R91PA44\SQLEXPRESS;DATABASE=bdsistema")
            print("Conexion establecida")
        except Exception as ex:
            print("Error de conexión" + str(ex))
            
    def cerrarConexionBD(self):
        self.conexion.close()