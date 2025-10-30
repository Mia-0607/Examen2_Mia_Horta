from modelo.usuario import Usuario
from modelo.conexionbd import ConexionBD

class UsuarioDAO:
    def __init__(self):
        self.bd = ConexionBD()
        self.cliente = Usuario()
    
    def validarUsuario(self):
        self.bd.establecerrConexionBD()
        cursor = self.bd.conexion.cursor()
        sp = "exec [dbo].[sp_validar_usuario] @nombre_usuario=?, @password=?"
        param = (self.cliente.nombre_usuario, self.cliente.password)
        cursor.execute(sp, param)
        filas = cursor.fetchall()  
        self.bd.cerrarConexionBD()  
        return filas