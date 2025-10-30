from modelo.cliente import Cliente
from modelo.conexionbd import ConexionBD

class ClienteDAO:
    def __init__(self):
        self.bd = ConexionBD()
        self.cliente = Cliente()
        
    def listarClientes(self):
        self.bd.establecerrConexionBD()
        cursor = self.bd.conexion.cursor()
        sp = "exec [dbo].[sp_listar_clientes]"
        cursor.execute(sp)
        filas = cursor.fetchall()  
        self.bd.cerrarConexionBD()  
        return filas    
    
    def guardarCliente(self):
        self.bd = ConexionBD()
        self.bd.establecerrConexionBD()
        #hacemos la conexion
        cursor = self.bd.conexion.cursor()
        sp = 'exec [dbo].[sp_insertar_cliente] @numero=?, @nombre=?, @correo_electronico=?, @direccion=?'   
        param = (self.cliente.numero, self.cliente.nombre, self.cliente.correo_electronico, self.cliente.direccion)
        cursor.execute(sp, param)     
        cursor.commit()
        
        self.bd.cerrarConexionBD()

    def actualizarCliente(self):
        self.bd = ConexionBD()
        self.bd.establecerrConexionBD()
        #hacemos la conexion
        cursor = self.bd.conexion.cursor()
        sp = 'exec [dbo].[sp_actualizar_cliente] @numero=?, @nombre=?, @correo_electronico=?, @direccion=?'   
        param = (self.cliente.numero, self.cliente.nombre, self.cliente.correo_electronico, self.cliente.direccion)
        cursor.execute(sp, param)     
        cursor.commit()
        
        self.bd.cerrarConexionBD()
        
    def eliminarCliente(self):
        self.bd = ConexionBD()
        self.bd.establecerrConexionBD()
        #hacemos la conexion
        cursor = self.bd.conexion.cursor()
        sp = 'exec [dbo].[sp_eliminar_cliente] @numero=?'   
        param = (self.cliente.numero,)
        cursor.execute(sp, param)     
        cursor.commit()
        
        self.bd.cerrarConexionBD()
        
    def buscarCliente(self):
        self.bd.establecerrConexionBD()
        cursor = self.bd.conexion.cursor()
        sp = "exec [dbo].[sp_buscar_cliente] @numero=?"
        param = (self.cliente.numero)
        cursor.execute(sp, param)
        filas = cursor.fetchall()
            
        self.bd.cerrarConexionBD()
        return filas